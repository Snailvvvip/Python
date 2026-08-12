import logging
import os
from DrissionPage import ChromiumPage, ChromiumOptions
from app.config import Config

logger = logging.getLogger(__name__)
# 定义一组DOM选择器，用于查找JD内容,这里面可以放置不同的招聘网站的JD描述的选择器
DOM_SELECTORS = (
    ".describtion__detail-content",
    ".summary-plane",
    ".job-detail-content",
    "css:div[class*='describtion']",
    "css:div[class*='job-detail']",
)


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url.startswith("http"):
        url = "https://" + url.lstrip("/")
    return url


# 判断是否使用无头浏览器
def _browser_headless() -> bool:
    # 从环境变量获取JD_BROWSER_HEADLESS，默认为"0"，等于"1"则为无头模式
    return os.getenv("JD_BROWSER_HEADLESS", "0") == "1"


def _create_browser_page():
    options = ChromiumOptions()
    # 如果无头模式，设置无头
    if _browser_headless():
        options.headless()
    # 关闭自动化检测功能
    options.set_argument("--disable-blink-features=AutomationControlled")
    # 关闭首次运行弹窗
    options.set_argument("--no-first-run")
    # 不询问是否设为默认浏览器
    options.set_argument("--no-default-browser-check")
    # 从环境变量获取用户数据目录
    user_data = os.getenv("JD_BROWSER_USER_DATA", "").strip()
    # 获取浏览器Profile
    profile = os.getenv("JD_BROWSER_PROFILE", "Default").strip()
    # 如果设置了用户数据
    if user_data:
        # 指定用户数据路径
        options.set_user_data_path(user_data)
        # 指定Profile目录
        options.set_argument(f"--profile-directory={profile}")
    return ChromiumPage(options)


def _extract_from_dom(page):
    for selector in DOM_SELECTORS:
        try:
            element = page.ele(selector, timeout=3)
            if not element:
                continue
            text = (element.text or "").strip()
            if len(text) >= 30:
                return text
        except Exception:
            continue
    return None


def _fetch_page(url: str):
    page = _create_browser_page()
    try:
        # 加载指定URL
        page.get(url)
        # 等待页面文档加载完成，最长是20秒
        page.wait.doc_loaded(timeout=20)
        # 再等2秒，保证资源加载完毕
        page.wait(2)
        # 从页面中提取指定DOM元素中的文本内容
        dom_text = _extract_from_dom(page)
        return dom_text
    finally:
        try:
            page.quit()
        except Exception:
            logger.warning("关闭浏览器实例失败", exc_info=True)


def parse_jd_url(url: str) -> str:
    # 对URL地址标准化
    normalized = normalize_url(url)
    dom_text = ""
    try:
        dom_text = _fetch_page(normalized)
    except Exception as exc:
        logger.warning("从JD链接中抓取文本失败:%s", exc)
        raise ValueError("链接访问失败，请直接粘贴JD文本") from exc
    if not dom_text:
        raise ValueError("链接访问失败，请直接粘贴JD文本")
    return dom_text


def validate_jd_text(jd_text: str) -> str:
    text = jd_text.strip()
    if len(text) < 20:
        raise ValueError("JD内容过短，请粘贴完整的岗位描述")
    if len(text) > Config.MAX_JD_LENGTH:
        raise ValueError(f"JD内容不能超过{Config.MAX_JD_LENGTH}字")
    return text
