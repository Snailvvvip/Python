// 立即执行函数，形成作用域
(function () {
    // 显示提示信息（Toast）的方法
    function showToast(message) {
        // 获取id为app-toast的元素
        let toast = document.getElementById("app-toast");
        // 如果还没创建，则新建一个提示元素
        if (!toast) {
            // 创建div元素
            toast = document.createElement("div");
            // 设置id为app-toast
            toast.id = "app-toast";
            // 设置class为app-toast
            toast.className = "app-toast";
            // 添加到页面body
            document.body.appendChild(toast);
        }
        // 设置提示内容
        toast.textContent = message;
        // 添加显示的类
        toast.classList.add("is-visible");
        // 清除上一个定时器
        clearTimeout(toast._timer);
        // 2秒后隐藏提示信息
        toast._timer = setTimeout(() => toast.classList.remove("is-visible"), 2000);
    }

    // 复制文本到剪贴板的异步方法
    async function copyText(text, successMessage) {
        // 如果文本为空则返回false
        if (!text) return false;
        try {
            // 尝试写入剪贴板
            await navigator.clipboard.writeText(text);
            // 显示复制成功的提示
            showToast(successMessage);
            // 返回true表示成功
            return true;
        } catch (e) {
            // 复制失败显示错误提示
            showToast("复制失败，请手动选择文本复制");
            // 返回false表示失败
            return false;
        }
    }

    // 为所有表单添加提交时的处理
    document.querySelectorAll("form").forEach((form) => {
        // 绑定表单submit事件
        form.addEventListener("submit", () => {
            // 查找所有提交按钮
            form.querySelectorAll('button[type="submit"], input[type="submit"]').forEach((btn) => {
                // 如果按钮已禁用则跳过
                if (btn.disabled) return;
                // 禁用按钮，防止重复提交
                btn.disabled = true;
                // 获取加载中的提示文本
                const loadingText = btn.dataset.loadingText;
                // 如果存在加载文本，切换显示加载文本
                if (loadingText) {
                    // 保存原始文本
                    btn.dataset.originalText = btn.textContent;
                    // 显示加载中的文本
                    btn.textContent = loadingText;
                }
            });
        });
    });

    // 为所有带copy-edit类的按钮添加复制事件
    document.querySelectorAll(".copy-edit").forEach((btn) => {
        // 绑定点击事件
        btn.addEventListener("click", async () => {
            // 查找最近的edit-item内的edit-suggested内容，去除两端空白
            const text = btn.closest(".edit-item")?.querySelector(".edit-suggested")?.textContent.trim() || "";
            // 复制文本并显示提示
            await copyText(text, "已复制");
        });
    });

    // 给“全部复制”按钮绑定点击事件
    document.getElementById("copy-all-edits")?.addEventListener("click", async () => {
        // 收集所有edit-suggested内容，并去除空白
        const texts = [...document.querySelectorAll(".edit-suggested")].map((el) => el.textContent.trim());
        // 合并所有内容用两个换行分隔并复制
        await copyText(texts.join("\n\n"), "已全部复制");
    });

    // 将showToast函数挂到window对象，供其他地方使用
    window.appShowToast = showToast;
    // 将copyText函数挂到window对象，供其他地方使用
    window.appCopyText = copyText;
})();
