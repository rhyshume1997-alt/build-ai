// Marks the current page in the menu.
// TODO: add the new gallery link once the photos are approved
document.querySelectorAll("nav a").forEach(function (a) {
  if (a.getAttribute("href") === location.pathname.split("/").pop()) {
    a.setAttribute("aria-current", "page");
  }
});
