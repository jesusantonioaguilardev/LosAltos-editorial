/* Los Altos — menú, reloj, filtros del equipo, WhatsApp y aparición de secciones. */
(function () {
  'use strict';
  function idioma() { return window.LA_idioma ? window.LA_idioma() : 'es'; }

  /* Encabezado: fondo al bajar */
  var encabezado = document.querySelector('.encabezado');
  function fondo() { encabezado.classList.toggle('solido', window.scrollY > 20); }
  window.addEventListener('scroll', fondo, { passive: true });
  fondo();

  /* Menú en celular */
  var botonMenu = document.querySelector('.boton-menu');
  var menu = document.getElementById('menu');
  var ETIQ = { es: ['Abrir menú', 'Cerrar menú'], en: ['Open menu', 'Close menu'] };
  function etiquetaMenu() { botonMenu.setAttribute('aria-label', ETIQ[idioma()][menu.classList.contains('abierto') ? 1 : 0]); }
  function cerrarMenu() {
    menu.classList.remove('abierto'); encabezado.classList.remove('menu-abierto');
    document.documentElement.style.overflow = ''; botonMenu.setAttribute('aria-expanded', 'false'); etiquetaMenu();
  }
  botonMenu.addEventListener('click', function () {
    var abierto = menu.classList.toggle('abierto');
    encabezado.classList.toggle('menu-abierto', abierto);
    document.documentElement.style.overflow = abierto ? 'hidden' : '';
    botonMenu.setAttribute('aria-expanded', abierto ? 'true' : 'false');
    etiquetaMenu();
  });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) cerrarMenu(); });
  window.addEventListener('resize', function () { if (window.innerWidth > 1240) cerrarMenu(); });
  document.addEventListener('la:idioma', etiquetaMenu);

  /* Reloj de Hermosillo */
  var reloj = document.getElementById('reloj');
  function hora() {
    try {
      reloj.textContent = new Intl.DateTimeFormat('es-MX', { timeZone: 'America/Hermosillo', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false }).format(new Date());
    } catch (e) { reloj.textContent = ''; }
  }
  if (reloj) { hora(); setInterval(hora, 1000); }

  /* Filtros del equipo */
  var filtros = document.querySelectorAll('.filtros button');
  var tarjetas = document.querySelectorAll('.tarjetas figure');
  filtros.forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-filtro');
      filtros.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      tarjetas.forEach(function (t) { t.hidden = f !== 'todos' && t.getAttribute('data-area') !== f; });
    });
  });

  /* WhatsApp: mensajes ya escritos en el idioma activo */
  var WSP = {
    cita: { num: '526623800030', es: 'Hola, quiero agendar una cita para consulta.', en: 'Hello, I would like to book a consultation.' },
    tms: { num: '526623800030', es: 'Hola, quiero información sobre la terapia TMS para la depresión.', en: 'Hello, I would like information about TMS therapy for depression.' },
    urgencias: { num: '526621387801', es: 'Hola, necesito información sobre internamiento o una urgencia.', en: 'Hello, I need information about an admission or an emergency.' }
  };
  function enlacesWsp() {
    document.querySelectorAll('[data-wsp]').forEach(function (a) {
      var o = WSP[a.getAttribute('data-wsp')];
      a.href = 'https://wa.me/' + o.num + '?text=' + encodeURIComponent(o[idioma()]);
    });
  }
  enlacesWsp();
  document.addEventListener('la:idioma', enlacesWsp);

  var wspBoton = document.querySelector('.wsp-boton');
  var wspMenu = document.getElementById('wsp-menu');
  function cerrarWsp() { wspMenu.hidden = true; wspBoton.setAttribute('aria-expanded', 'false'); }
  wspBoton.addEventListener('click', function (e) {
    e.stopPropagation();
    var abrir = wspMenu.hidden;
    wspMenu.hidden = !abrir;
    wspBoton.setAttribute('aria-expanded', abrir ? 'true' : 'false');
    if (abrir) wspMenu.querySelector('a').focus();
  });
  wspMenu.addEventListener('click', function (e) { if (e.target.closest('a')) cerrarWsp(); });
  document.addEventListener('click', function (e) { if (!wspMenu.hidden && !wspMenu.contains(e.target)) cerrarWsp(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { cerrarWsp(); cerrarMenu(); } });

  /* Aparición suave al bajar */
  var elementos = document.querySelectorAll('.aparece');
  if ('IntersectionObserver' in window) {
    var obs = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('visible'); obs.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
    elementos.forEach(function (el) { obs.observe(el); });
  } else {
    elementos.forEach(function (el) { el.classList.add('visible'); });
  }

  var anio = document.getElementById('anio');
  if (anio) anio.textContent = new Date().getFullYear();
})();
