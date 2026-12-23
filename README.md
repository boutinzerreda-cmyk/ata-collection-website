
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>نموذج التواصل</title>
<style>
body {
  background: #080d18;
  color: white;
  font-family: Arial;
  display: grid;
  place-items: center;
  min-height: 100vh;
}
form {
  background: #152238;
  padding: 30px;
  border-radius: 15px;
  width: 300px;
}
input, textarea, button {
  box-sizing: border-box;
  width: 100%;
  padding: 12px;
  margin: 8px 0;
  border-radius: 8px;
  border: none;
}
button {
  background: #087cff;
  color: white;
  cursor: pointer;
}
</style>
</head>
<body>

<form id="contact">
<h2>تواصل معنا</h2>

<input name="name" placeholder="الاسم الكامل" required>

<input name="email" type="email"
placeholder="البريد الإلكتروني" required>

<textarea name="message"
placeholder="اكتب رسالتك" required></textarea>

<label>
<input type="checkbox" required>
أوافق على إرسال المعلومات التي أدخلتها.
</label>

<button type="submit">إرسال</button>
<p id="status"></p>
</form>

<script>
document.getElementById("contact")
.addEventListener("submit", async (e) => {
  e.preventDefault();

  const form = new FormData(e.target);

  const data = Object.fromEntries(form.entries());

  const response = await fetch("/submit", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  });

  document.getElementById("status").textContent =
    response.ok ? "تم الإرسال بنجاح!" : "حدث خطأ.";
});
</script>

</body>
</html>
