document.querySelectorAll(".search-form").forEach((form) => {
    form.addEventListener("submit", () => {
        const button = form.querySelector("button");
        if (button && form.checkValidity()) {
            button.disabled = true;
            button.textContent = "Searching…";
        }
    });
});

document.querySelectorAll("img").forEach((image) => {
    image.addEventListener("error", () => {
        image.closest(".card-poster, .poster-wrap")?.classList.add("image-missing");
        image.remove();
    });
});
