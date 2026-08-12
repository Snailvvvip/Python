import json
import logging
import re
from openai import APIConnectionError, APIStatusError, AuthenticationError, OpenAI

# 导入current_app，它代表当前的应用配置
from flask import current_app

logger = logging.getLogger(__name__)
# 定义有效的推荐动作集合
VALID_RECOMMEND = {"apply", "watch", "skip"}


def _format_api_error(exc: Exception) -> str:
    if isinstance(exc, AuthenticationError):
        return "API KEY无效，请检查API KEY是否正确"
    if isinstance(exc, APIStatusError):
        detail = exc.message
        logger.error("LLM API 错误，%s:%s", exc.status_code, detail)
        if exc.status_code == 402:
            return "LLM账户余额不足，请充值重试"
        if detail:
            return f"AI分析请求失败:{detail}"
        return f"AI分析请求失败，(HTTP {exc.status_code})"
    if isinstance(exc, APIConnectionError):
        logger.error("LLM网络错误:%s", exc)
        return "AI网络请求失败，请检查网络或API地址"
    logger.error("未知错误:%s", exc)
    return "API分析请求失败,请稍后重试"


def _truncate(text: str, max_chars: int, label: str):
    if len(text) <= max_chars:
        return text
    logger.info("%s过长(%d字)，截断至%d字", label, len(text), max_chars)
    return text[:max_chars] + "\n\n[内容已截断]"


def _build_system_prompt():
    return (
        "你是资深的技术招聘专家，请根据简历和JD做匹配分析。"
        "必须严格输出JSON，不要输出JSON以外的其它任何内容"
        "score为0-100整数，recommand_apply只能是apply、watch、skip之一"
        "resume_edits至少3条，每条包含section、original、suggested、reason"
    )


def _build_user_prompt(resume_text, jd_text, *, retry_hint: bool = False):
    schema = {
        "score": 82,
        "recommend_apply": "apply",
        "recommend_reason": "一句话决策理由",
        "hard_requirements": {
            "experience": {"required": "3-5年", "match": True, "note": ""},
            "eduction": {"required": "本科", "match": True, "note": ""},
            "city": {"required": "上海", "match": True, "note": ""},
            "salary": {"required": "20-40K", "match": None, "note": ""},
        },
        "skills": {"matched": ["Python"], "missing": ["Go"], "bonus": ["Redis"]},
        "resume_edits": [
            {
                "section": "项目经验",
                "original": "原文",
                "suggested": "改后",
                "reason": "改写理由",
            }
        ],
        "learning_path": {
            "needed": True,
            "items": [
                {"skill": "Go", "priority": "中", "estimated_weeks": 4, "resources": []}
            ],
        },
    }
    prompt = (
        f"[职位描述]\n{jd_text}\n\n"
        f"[简历]\n{resume_text}\n\n"
        f"请按以下的JSON Schema 输出分析结果(仅输出JSON):\n"
        f"{json.dumps(schema,ensure_ascii=False,indent=2)}"
    )
    if retry_hint:
        prompt += (
            "\n\n上次输出的格式错误或字段不完整，请严格按照Schema重新输出完整的JSON"
        )
    return prompt


def _extract_json_content(raw):
    text = raw.strip()
    fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)```", text, re.IGNORECASE)
    if fence_match:
        return fence_match.group(1).strip()
    return text


def _normalize_score(score):
    if isinstance(score, bool):
        raise ValueError("score必须是数字")
    if isinstance(score, float):
        score = int(round(score))
    if isinstance(score, str) and score.isdigit():
        score = int(score)
    if not isinstance(score, int) or score < 0 or score > 100:
        raise ValueError("score必须是0-100之间的整数")
    return score


def _validate_result(data: dict):
    # 规范化分数
    data["score"] = _normalize_score(data.get("score"))

    # 获取推荐字段
    recommend = data.get("recommend_apply")
    # 如果推荐字段无效，抛出异常
    if recommend not in VALID_RECOMMEND:
        raise ValueError("recommend_apply 无效")

    # 若无推荐理由，抛出异常
    if not data.get("recommend_reason"):
        raise ValueError("缺少 recommend_reason")

    # 获取简历修改项
    resume_edits = data.get("resume_edits")
    # 如果 resume_edits 不是列表或为空，抛出异常
    if not isinstance(resume_edits, list) or not resume_edits:
        raise ValueError("resume_edits 不能为空")

    # 用于存放校验后的编辑项
    normalized_edits = []
    # 遍历每一个编辑项，格式化内容
    for item in resume_edits:
        # 只处理字典类型的项
        if not isinstance(item, dict):
            continue
        # 获取并去除前后空白
        section = str(item.get("section", "")).strip()
        original = str(item.get("original", "")).strip()
        suggested = str(item.get("suggested", "")).strip()
        reason = str(item.get("reason", "")).strip()
        # 若所有字段都不为空则添加到列表
        if section and original and suggested and reason:
            normalized_edits.append(
                {
                    "section": section,
                    "original": original,
                    "suggested": suggested,
                    "reason": reason,
                }
            )
    # 若没有有效编辑项，抛出异常
    if not normalized_edits:
        raise ValueError("resume_edits 格式无效")
    # 更新结果为格式化后的编辑项
    data["resume_edits"] = normalized_edits

    # 获取 skills 字段
    skills = data.get("skills")
    # skills 必须为字典
    if not isinstance(skills, dict):
        raise ValueError("skills 格式无效")
    # 对 skills 下的各类技能字段做规范化
    for key in ("matched", "missing", "bonus"):
        items = skills.get(key, [])
        # 如果不是列表则置空
        if not isinstance(items, list):
            skills[key] = []
        else:
            # 去肥空白，仅保留真实内容
            skills[key] = [str(s).strip() for s in items if str(s).strip()]
    # 回写规范化后的 skills
    data["skills"] = skills

    # 返回校验和规范化后的数据
    return data


def _call_llm(resume_text: str, jd_text: str, *, retry_hint: bool = False):
    from app.config import Config

    resume_text = _truncate(resume_text, Config.MAX_AI_RESUME_CHARS, "简历")
    jd_text = _truncate(jd_text, Config.MAX_JD_LENGTH, "岗位描述")
    api_key = current_app.config.get("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        raise ValueError("未配置DEEPSEEK_API_KEY，请在.env中配置")
    base_url = current_app.config.get(
        "DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"
    ).strip()
    if not base_url:
        raise ValueError("未配置DEEPSEEK_BASE_URL，请在.env中配置")
    model = current_app.config.get("DEEPSEEK_MODEL", "deepseek-v4-pro").strip()
    if not model:
        raise ValueError("未配置DEEPSEEK_MODEL，请在.env中配置")
    client = OpenAI(api_key=api_key, base_url=base_url, timeout=120)
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": _build_system_prompt()},
            {
                "role": "user",
                "content": _build_user_prompt(
                    resume_text, jd_text, retry_hint=retry_hint
                ),
            },
        ],
    )
    content = response.choices[0].message.content
    data = json.loads(_extract_json_content(content))
    return _validate_result(data)


def analyze_resume_jd(resume_text: str, jd_text: str):
    # 标记是否要重试
    retry_hint = False
    # 上一个错误对象
    last_error: Exception | None = None
    # 最多重试2次
    for attempt in range(2):
        try:
            return _call_llm(resume_text, jd_text, retry_hint=retry_hint)
        except (APIConnectionError, APIStatusError) as exc:
            raise ValueError(_format_api_error(exc)) from exc
        except json.JSONDecodeError as exc:
            last_error = exc
            logger.warning(f"AI返回的JSON解析失败（第%d次）:%s", attempt + 1, exc)
        except ValueError as exc:
            last_error = exc
            logger.warning(f"AI返回校验失败（第%d次）:%s", attempt + 1, exc)
        # 首次失败后，第二次尝试的时候增加重试提示
        if attempt == 0:
            retry_hint = True
            continue
