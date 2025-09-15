// ==============================
// Global JS for Portfolio Project
// ==============================

// Accessibility: only show focus outlines when using keyboard
(function () {
  function handleFirstTab(e) {
    if (e.key === "Tab") {
      document.documentElement.classList.add("user-is-tabbing");
      window.removeEventListener("keydown", handleFirstTab);
    }
  }
  window.addEventListener("keydown", handleFirstTab);
})();

// ==============================
// Search Bar Interaction
// ==============================
document.addEventListener("DOMContentLoaded", function () {
  const searchForm = document.querySelector(".search-bar");
  if (searchForm) {
    const input = searchForm.querySelector("input[type='search']");
    const button = searchForm.querySelector("button");

    // Handle Enter key
    input.addEventListener("keypress", function (e) {
      if (e.key === "Enter") {
        e.preventDefault();
        performSearch(input.value);
      }
    });

    // Handle Button click
    button.addEventListener("click", function () {
      performSearch(input.value);
    });
  }

  function performSearch(query) {
    if (!query.trim()) {
      alert("Please enter a search term.");
      return;
    }
    // Placeholder: in real app, you would redirect or filter results
    alert("Searching for: " + query);
  }
});

// ==============================
// Flash Message Auto-hide
// (for Django messages framework)
// ==============================
document.addEventListener("DOMContentLoaded", function () {
  const alerts = document.querySelectorAll(".alert");
  alerts.forEach((alert) => {
    setTimeout(() => {
      alert.style.opacity = "0";
      setTimeout(() => alert.remove(), 500);
    }, 4000);
  });
});

// ==============================
// File/Image Upload Preview
// ==============================
document.addEventListener("DOMContentLoaded", function () {
  const fileInputs = document.querySelectorAll("input[type='file']");
  fileInputs.forEach((input) => {
    input.addEventListener("change", function () {
      const preview = document.createElement("img");
      preview.style.maxWidth = "200px";
      preview.style.marginTop = "0.5rem";

      if (input.files && input.files[0]) {
        const reader = new FileReader();
        reader.onload = function (e) {
          preview.src = e.target.result;
          // If preview already exists, replace it
          const next = input.nextElementSibling;
          if (next && next.tagName === "IMG") {
            next.src = e.target.result;
          } else {
            input.parentNode.insertBefore(preview, input.nextSibling);
          }
        };
        reader.readAsDataURL(input.files[0]);
      }
    });
  });
});
