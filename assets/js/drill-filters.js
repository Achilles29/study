(() => {
 'use strict';
 const data = document.getElementById('drill-filter-scopes');
 const form = document.querySelector('.drill-form');
 if (!data || !form) return;

 let scopes;
 try { scopes = JSON.parse(data.textContent); } catch (_) { return; }
 const grade = form.querySelector('[name="grade_id"]');
 const subject = form.querySelector('[name="subject_id"]');
 const difficulty = form.querySelector('[name="question_difficulty"]');
 const count = form.querySelector('[name="count"]');
 const countHelp = document.getElementById('count-help');
 const labels = { easy: 'Mudah', medium: 'Sedang', hard: 'Susah' };
 if (!grade || !subject || !difficulty || !count) return;

 const findScope = () => scopes.find(scope => String(scope.grade_id) === grade.value && String(scope.subject_id) === subject.value);
 function updateDifficulty(preserve) {
  const previous = preserve ? difficulty.value : '';
  const scope = findScope();
  difficulty.replaceChildren(new Option(scope ? 'Campuran acak' : 'Pilih mapel dahulu', ''));
  if (scope) {
   Object.entries(labels).forEach(([key, label]) => {
    const available = Number(scope[`${key}_total`]);
    if (available > 0) difficulty.add(new Option(label, key));
   });
  }
  difficulty.disabled = !scope;
  if (scope && previous && [...difficulty.options].some(option => option.value === previous)) difficulty.value = previous;
  updateCount();
 }
 function updateCount() {
  const scope = findScope();
  const filtered = scope && labels[difficulty.value] ? Number(scope[`${difficulty.value}_total`]) : Number(scope?.total || 0);
  const maximum = scope ? Math.min(50, filtered) : 50;
  count.max = String(Math.max(1, maximum));
  count.disabled = !scope;
  if (scope && Number(count.value) > maximum) count.value = String(maximum);
  if (countHelp) countHelp.textContent = scope
   ? 'Jumlah soal dibatasi sesuai pilihanmu.'
   : 'Pilih kelas dan mata pelajaran terlebih dahulu.';
 }
 function updateSubjects(preserve) {
  const previous = preserve ? subject.value : '';
  const matching = scopes.filter(scope => String(scope.grade_id) === grade.value);
  subject.replaceChildren(new Option(matching.length ? 'Pilih mata pelajaran' : (grade.value ? 'Belum ada mapel dengan soal aktif' : 'Pilih kelas dahulu'), ''));
  matching.forEach(scope => subject.add(new Option(scope.subject_name, String(scope.subject_id))));
  subject.disabled = matching.length === 0;
  if (previous && matching.some(scope => String(scope.subject_id) === previous)) subject.value = previous;
  updateDifficulty(preserve);
 }

 grade.addEventListener('change', () => updateSubjects(false));
 subject.addEventListener('change', () => updateDifficulty(false));
 difficulty.addEventListener('change', updateCount);
 updateSubjects(true);
})();
