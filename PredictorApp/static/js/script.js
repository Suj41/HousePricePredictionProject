  /* Add styling to Django-rendered form widgets */
  document.querySelectorAll('input, select').forEach(el => {
    if (el.type === 'hidden') return;
    el.style.cssText = '';
  });

  /* Number-only enforcement on numeric fields */
  ['id_bedrooms','id_bathrooms','id_parking'].forEach(id => {
    const el = document.getElementById(id);
    if (el) el.addEventListener('input', () => {
      el.value = el.value.replace(/[^0-9]/g,'');
    });
  });