document.addEventListener("DOMContentLoaded", () => {
    const dateElement = document.getElementById("current-date");

    if (dateElement) {
        const now = new Date();

        dateElement.textContent = now.toLocaleDateString(
            undefined,
            {
                month: "short",
                day: "numeric",
                year: "numeric"
            }
        );
    }

    const flashMessages = document.querySelectorAll(".flash");

    flashMessages.forEach((message) => {
        setTimeout(() => {
            message.style.opacity = "0";
            message.style.transform = "translateY(-5px)";

            setTimeout(() => {
                message.remove();
            }, 250);
        }, 4500);
    });
});


function confirmDelete() {
    return window.confirm(
        "Are you sure you want to delete this task?"
    );
}


function copyCookie(btn) {
    const text = document.getElementById("expired-cookie").textContent;
    const done = () => { btn.textContent = "Copied"; };

    if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, () => legacyCopy(text, done));
    } else {
        legacyCopy(text, done);
    }
}


function legacyCopy(text, done) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "0";
    ta.style.left = "0";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    ta.setSelectionRange(0, text.length);

    try {
        if (document.execCommand("copy")) {
            done();
        }
    } finally {
        ta.remove();
    }
}
