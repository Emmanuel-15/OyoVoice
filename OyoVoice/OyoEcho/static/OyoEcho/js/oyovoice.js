"use strict";

document.documentElement.classList.add("js");

const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#primary-navigation");

if (menuToggle && navigation) {
    const closeNavigation = () => {
        menuToggle.setAttribute("aria-expanded", "false");
        navigation.classList.remove("is-open");
    };

    menuToggle.addEventListener("click", () => {
        const isExpanded = menuToggle.getAttribute("aria-expanded") === "true";
        menuToggle.setAttribute("aria-expanded", String(!isExpanded));
        navigation.classList.toggle("is-open", !isExpanded);
    });

    navigation.addEventListener("click", (event) => {
        if (event.target instanceof Element && event.target.closest("a")) {
            closeNavigation();
        }
    });

    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            closeNavigation();
        }
    });
}

document.querySelectorAll(".featured-carousel").forEach((carousel) => {
    const track = carousel.querySelector(".image-carousel");
    const previousButton = carousel.querySelector(".carousel-control-prev");
    const nextButton = carousel.querySelector(".carousel-control-next");

    if (!track || !previousButton || !nextButton) {
        return;
    }

    const updateControls = () => {
        previousButton.disabled = track.scrollLeft <= 1;
        nextButton.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 1;
    };

    const scrollTrack = (direction) => {
        const firstCard = track.querySelector(".carousel-slide");
        const gap = Number.parseFloat(getComputedStyle(track).columnGap) || 0;
        const distance = firstCard ? firstCard.getBoundingClientRect().width + gap : track.clientWidth;

        track.scrollBy({
            left: direction * distance,
            behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
        });
    };

    previousButton.addEventListener("click", () => scrollTrack(-1));
    nextButton.addEventListener("click", () => scrollTrack(1));
    track.addEventListener("scroll", () => window.requestAnimationFrame(updateControls));
    window.addEventListener("resize", updateControls);
    updateControls();
});

document.querySelectorAll(".js-filter-form").forEach((form) => {
    const searchInput = form.querySelector("[data-filter-search]");
    const categorySelect = form.querySelector("[data-filter-category]");
    const statusSelect = form.querySelector("[data-filter-status]");
    const section = form.closest("section") || document;
    const cards = Array.from(section.querySelectorAll("[data-filter-card]"));
    const emptyState = section.querySelector("[data-filter-empty]");
    const resultCount = section.querySelector("[data-results-count]");

    if (!cards.length) {
        return;
    }

    const updateResults = () => {
        const query = searchInput ? searchInput.value.trim().toLocaleLowerCase() : "";
        const category = categorySelect ? categorySelect.value : "";
        const status = statusSelect ? statusSelect.value : "";
        let visibleCount = 0;

        cards.forEach((card) => {
            const matchesQuery = (card.dataset.search || "").toLocaleLowerCase().includes(query);
            const matchesCategory = !category || card.dataset.category === category;
            const matchesStatus = !status || card.dataset.status === status;
            const isVisible = matchesQuery && matchesCategory && matchesStatus;
            card.hidden = !isVisible;
            visibleCount += Number(isVisible);
        });

        if (emptyState) {
            emptyState.hidden = visibleCount > 0;
        }
        if (resultCount) {
            resultCount.textContent = `${visibleCount} ${visibleCount === 1 ? "achievement" : "achievements"}`;
        }
    };

    searchInput?.addEventListener("input", updateResults);
    categorySelect?.addEventListener("change", updateResults);
    statusSelect?.addEventListener("change", updateResults);
    updateResults();
});

const revealItems = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const observer = new IntersectionObserver((entries, currentObserver) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("is-visible");
                currentObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.08 });

    revealItems.forEach((item) => observer.observe(item));
} else {
    revealItems.forEach((item) => item.classList.add("is-visible"));
}
