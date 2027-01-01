document.addEventListener("DOMContentLoaded", () => {
  const cancelForms = document.querySelectorAll('form[action*="cancel"]');

  cancelForms.forEach((form) => {
    form.addEventListener("submit", (event) => {
      const confirmed = confirm("Are you sure you want to cancel this reservation?");
      if (!confirmed) {
        event.preventDefault();
      }
    });
  });
});