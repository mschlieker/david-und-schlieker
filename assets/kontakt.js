// Kontaktformular: sendet über Web3Forms, ohne dass die Empfängeradresse auf der Seite steht.
// Ist noch kein Zugangsschlüssel hinterlegt, öffnet sich ersatzweise das E-Mail-Programm mit der fertigen Nachricht.
document.querySelectorAll(".contact-form").forEach(function (form) {
  var status = form.querySelector(".form-status");
  var button = form.querySelector("button[type=submit]");

  function show(text, kind) {
    status.textContent = text;
    status.className = "form-status" + (kind ? " " + kind : "");
  }

  form.addEventListener("submit", async function (event) {
    event.preventDefault();
    if (!form.reportValidity()) return;
    var data = new FormData(form);
    if (data.get("botcheck")) return;

    if (!form.dataset.key) {
      var to = ["kontakt", "mortimer-schlieker.de"].join("@");
      var body = "Name: " + data.get("name") + "\nE-Mail: " + data.get("email") +
        "\nOrganisation: " + (data.get("organisation") || "–") + "\nAnliegen: " + data.get("anliegen") +
        "\n\n" + data.get("message");
      window.location.href = "mailto:" + to + "?subject=" + encodeURIComponent("Anfrage: " + data.get("anliegen")) +
        "&body=" + encodeURIComponent(body);
      show("Ihr E-Mail-Programm öffnet sich mit Ihrer Nachricht. Bitte senden Sie sie dort ab.");
      return;
    }

    button.disabled = true;
    show("Nachricht wird gesendet …");
    try {
      var response = await fetch(form.action, { method: "POST", headers: { Accept: "application/json" }, body: data });
      var result = await response.json();
      if (!result.success) throw new Error(result.message);
      form.reset();
      show("Danke, Ihre Nachricht ist angekommen. Wir melden uns persönlich bei Ihnen.", "ok");
    } catch (error) {
      show("Die Nachricht konnte nicht gesendet werden. Bitte versuchen Sie es in einigen Minuten noch einmal.", "error");
    } finally {
      button.disabled = false;
    }
  });
});
