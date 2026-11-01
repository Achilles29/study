(() => {
 'use strict';
 const data = document.getElementById('guest-scopes');
 if (!data) return;
 const scopes = JSON.parse(data.textContent);
 const grade = document.getElementById('guest-grade');
 const subject = document.getElementById('guest-subject');
 const count = document.getElementById('guest-count');
 const button = document.getElementById('guest-start');
 const stock = document.getElementById('guest-stock');
 const reset = (select, label) => { select.replaceChildren(new Option(label, '')); select.disabled = true; };
 function updateCount() {
  reset(count, 'Pilih jumlah soal'); button.disabled = true;
  const scope = scopes.find(s => String(s.grade_id) === grade.value && String(s.subject_id) === subject.value);
  stock.textContent = scope ? `${scope.total} soal tersedia. Pilih maksimal ${Math.min(50, Number(scope.total))} soal per sesi.` : 'Pilih mata pelajaran untuk melihat jumlah soal yang tersedia.';
  if (!scope) return;
  const max = Math.min(50, Number(scope.total));
  for (let n = 1; n <= max; n++) count.add(new Option(`${n} soal`, String(n)));
  count.disabled = false; count.value = String(Math.min(5, max)); button.disabled = false;
 }
 grade.addEventListener('change', () => {
  reset(subject, grade.value ? 'Pilih mata pelajaran' : 'Pilih kelas dahulu');
  scopes.filter(s => String(s.grade_id) === grade.value).forEach(s => subject.add(new Option(s.subject_name, String(s.subject_id))));
  subject.disabled = !grade.value; updateCount();
 });
 subject.addEventListener('change', updateCount);
 count.addEventListener('change', () => { button.disabled = !count.value; });
 document.getElementById('guest-start-form').addEventListener('submit', () => { button.disabled = true; button.textContent = 'Menyiapkan soal…'; });
 window.addEventListener('pageshow', () => { button.disabled = !(grade.value && subject.value && count.value); button.textContent = 'Mulai latihan gratis →'; });
})();
