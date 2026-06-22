/*!
 * django-uikit — Alpine.js component registry.
 *
 * Load this file BEFORE Alpine:
 *   <script defer src="{% static 'uikit/js/uikit.js' %}"></script>
 *   <script defer src="{% static 'uikit/js/vendor/alpine.min.js' %}"></script>
 *
 * Every interactive component is registered via Alpine.data() on alpine:init,
 * so components work in dynamically inserted content (HTMX swaps) too.
 */
(function () {
  'use strict';

  document.addEventListener('alpine:init', function () {
    var Alpine = window.Alpine;

    /* ── Dialog ──────────────────────────────────────────────────────────── */
    // CSS hooks: .dialog-open / .dialog-closing (see input.css)
    Alpine.data('uikitDialog', function () {
      return {
        state: 'closed', // closed | open | closing

        overlayClasses: function () {
          if (this.state === 'open')    return 'flex dialog-open';
          if (this.state === 'closing') return 'flex dialog-closing';
          return 'hidden';
        },

        show: function () {
          if (this.state === 'open') return;
          this.state = 'open';
          document.body.style.overflow = 'hidden';
          var root = this.$root;
          setTimeout(function () {
            var el = root.querySelector(
              '[data-dialog-panel] button:not([data-dialog-x]), ' +
              '[data-dialog-panel] input, [data-dialog-panel] select, ' +
              '[data-dialog-panel] textarea, [data-dialog-panel] [href]'
            );
            if (el) el.focus();
          }, 60);
        },

        hide: function () {
          if (this.state !== 'open') return;
          this.state = 'closing';
          var self = this;
          setTimeout(function () {
            if (self.state === 'closing') self.state = 'closed';
            document.body.style.overflow = '';
          }, 180); // dialog-panel-out dura 0.15s
        },

        // Delegated click inside the overlay: backdrop or any [data-dialog-close]
        onOverlayClick: function (e) {
          if (e.target.closest('[data-dialog-close]') ||
              (e.target.closest('[data-dialog-backdrop]') && !e.target.closest('[data-dialog-panel]'))) {
            this.hide();
          }
        }
      };
    });

    /* ── Sheet (panel lateral) ───────────────────────────────────────────── */
    // CSS hooks: .sheet-closing en el overlay + .sheet-out-{side} en el panel
    Alpine.data('uikitSheet', function (side) {
      return {
        state: 'closed', // closed | open | closing
        side: side || 'right',

        overlayClasses: function () {
          if (this.state === 'closed')  return 'hidden';
          if (this.state === 'closing') return 'sheet-closing';
          return '';
        },

        panelClasses: function () {
          if (this.state !== 'closing') return '';
          return { right: 'sheet-out-right', left: 'sheet-out-left',
                   top: 'sheet-out-top', bottom: 'sheet-out-bottom' }[this.side] || 'sheet-out-right';
        },

        show: function () {
          if (this.state === 'open') return;
          this.state = 'open';
          document.body.style.overflow = 'hidden';
        },

        hide: function () {
          if (this.state !== 'open') return;
          this.state = 'closing';
          var self = this;
          setTimeout(function () {
            if (self.state === 'closing') self.state = 'closed';
            document.body.style.overflow = '';
          }, 280); // sheet-out-* dura 0.28s
        },

        onOverlayClick: function (e) {
          if (e.target.closest('[data-sheet-close]') ||
              (e.target.closest('[data-sheet-backdrop]') && !e.target.closest('[data-sheet-panel]'))) {
            this.hide();
          }
        }
      };
    });

    /* ── Dropdown ────────────────────────────────────────────────────────── */
    // CSS hooks: .dd-open / .dd-closing en el root
    Alpine.data('uikitDropdown', function () {
      return {
        state: 'closed', // closed | open | closing

        rootClasses: function () {
          if (this.state === 'open')    return 'dd-open';
          if (this.state === 'closing') return 'dd-closing';
          return '';
        },

        toggle: function () { this.state === 'open' ? this.hide() : this.show(); },

        show: function () {
          this.state = 'open';
          var self = this;
          this.$nextTick(function () {
            var menu = self.$refs.menu;
            if (!menu) return;
            // Flip: abrir hacia arriba si no hay sitio debajo
            menu.style.top = ''; menu.style.bottom = '';
            var rect = self.$root.getBoundingClientRect();
            var mh = menu.getBoundingClientRect().height;
            var spaceBelow = window.innerHeight - rect.bottom;
            if (spaceBelow < mh + 8 && rect.top > mh + 8) {
              menu.style.top = 'auto'; menu.style.bottom = 'calc(100% + 4px)';
            } else {
              menu.style.top = 'calc(100% + 4px)'; menu.style.bottom = 'auto';
            }
          });
        },

        hide: function (immediate) {
          if (this.state !== 'open') return;
          if (immediate) { this.state = 'closed'; return; }
          this.state = 'closing';
          var self = this;
          setTimeout(function () {
            if (self.state === 'closing') self.state = 'closed';
          }, 150); // dd-out dura 0.10s
        },

        onMenuClick: function (e) {
          // Click en un item → cerrar ya (para que los links naveguen)
          if (e.target.closest('[data-dd-item]')) this.hide(true);
        }
      };
    });

    /* ── Menubar ─────────────────────────────────────────────────────────── */
    // CSS hooks: .mb-open en cada [data-mb-menu]
    Alpine.data('uikitMenubar', function () {
      return {
        active: null, // elemento [data-mb-menu] abierto

        openMenu: function (menu) {
          if (this.active && this.active !== menu) this.closeMenu(this.active);
          menu.classList.add('mb-open');
          var panel = menu.querySelector('[data-mb-panel]');
          if (panel) panel.classList.remove('hidden');
          var trigger = menu.querySelector('[data-mb-trigger]');
          if (trigger) trigger.setAttribute('aria-expanded', 'true');
          this.active = menu;
        },

        closeMenu: function (menu) {
          menu.classList.remove('mb-open');
          var panel = menu.querySelector('[data-mb-panel]');
          if (panel) panel.classList.add('hidden');
          var trigger = menu.querySelector('[data-mb-trigger]');
          if (trigger) trigger.setAttribute('aria-expanded', 'false');
          if (this.active === menu) this.active = null;
        },

        closeAll: function () { if (this.active) this.closeMenu(this.active); },

        onClick: function (e) {
          var trigger = e.target.closest('[data-mb-trigger]');
          if (trigger) {
            var menu = trigger.closest('[data-mb-menu]');
            if (menu) {
              menu.classList.contains('mb-open') ? this.closeMenu(menu) : this.openMenu(menu);
              return;
            }
          }
          var item = e.target.closest('[data-mb-item]');
          if (item) {
            var m = item.closest('[data-mb-menu]');
            if (m) this.closeMenu(m);
          }
        },

        // Con un menú ya abierto, pasar el ratón por otro trigger lo abre
        onHover: function (e) {
          if (!this.active) return;
          var trigger = e.target.closest('[data-mb-trigger]');
          if (trigger) {
            var menu = trigger.closest('[data-mb-menu]');
            if (menu && menu !== this.active) this.openMenu(menu);
          }
        }
      };
    });

    /* ── Nav menu ────────────────────────────────────────────────────────── */
    // CSS hooks: .nm-open en cada [data-nm-item]
    Alpine.data('uikitNavMenu', function () {
      return {
        active: null,
        closeTimer: null,

        clearClose: function () {
          if (this.closeTimer) { clearTimeout(this.closeTimer); this.closeTimer = null; }
        },

        openItem: function (item) {
          this.clearClose();
          if (this.active && this.active !== item) this.closeItem(this.active, true);
          var panel = item.querySelector('[data-nm-panel]');
          if (panel) panel.classList.remove('hidden');
          item.classList.add('nm-open');
          this.active = item;
        },

        closeItem: function (item, immediate) {
          if (!item.classList.contains('nm-open')) return;
          var self = this;
          if (immediate) {
            item.classList.remove('nm-open');
            var panel = item.querySelector('[data-nm-panel]');
            if (panel) panel.classList.add('hidden');
            if (this.active === item) this.active = null;
            this.clearClose();
          } else {
            this.closeTimer = setTimeout(function () { self.closeItem(item, true); }, 150);
          }
        },

        closeAll: function () { if (this.active) this.closeItem(this.active, true); },

        onClick: function (e) {
          var trigger = e.target.closest('[data-nm-trigger]');
          if (trigger) {
            var item = trigger.closest('[data-nm-item]');
            if (item) {
              item.classList.contains('nm-open') ? this.closeItem(item, true) : this.openItem(item);
              return;
            }
          }
          // Click en un link dentro del panel → cerrar
          if (e.target.closest('[data-nm-panel]')) this.closeAll();
        },

        onHover: function (e) {
          var item = e.target.closest('[data-nm-item]');
          if (item) {
            this.clearClose();
            if (this.active && this.active !== item && e.target.closest('[data-nm-trigger]')) {
              this.openItem(item);
            }
          }
        },

        onLeave: function (e) {
          if (!this.active) return;
          var item = e.target.closest('[data-nm-item]');
          if (item && item === this.active && !item.contains(e.relatedTarget)) {
            this.closeItem(item); // cierre diferido (da tiempo a llegar al panel)
          }
        }
      };
    });

    /* ── Sidebar ─────────────────────────────────────────────────────────── */
    // CSS hook: .sidebar-collapsed. Persiste en localStorage solo si hay storage key.
    Alpine.data('uikitSidebar', function (initCollapsed, storageKey) {
      return {
        collapsed: !!initCollapsed,
        storageKey: storageKey ? 'uikit-sb:' + storageKey : null,

        init: function () {
          if (!this.storageKey) return;
          try {
            var stored = localStorage.getItem(this.storageKey);
            if (stored !== null) this.collapsed = stored === '1';
          } catch (e) { /* localStorage no disponible */ }
        },

        toggle: function () {
          this.collapsed = !this.collapsed;
          if (this.storageKey) {
            try { localStorage.setItem(this.storageKey, this.collapsed ? '1' : '0'); } catch (e) {}
          }
        }
      };
    });

    /* ── Sidebar hover (hover="true") ───────────────────────────────────── */
    // pinned=true  → sidebar fijo abierto (independiente del hover)
    // pinned=false → sidebar colapsado; se expande al hacer hover y se pliega al salir
    Alpine.data('uikitSidebarHover', function (initCollapsed, storageKey) {
      return {
        pinned: !initCollapsed,
        hovered: false,
        storageKey: storageKey ? 'uikit-sb:' + storageKey : null,

        get collapsed () { return !this.pinned && !this.hovered; },

        init: function () {
          if (!this.storageKey) return;
          try {
            var stored = localStorage.getItem(this.storageKey);
            if (stored !== null) this.pinned = stored === '1';
          } catch (e) {}
        },

        toggle: function () {
          this.pinned = !this.pinned;
          if (this.storageKey) {
            try { localStorage.setItem(this.storageKey, this.pinned ? '1' : '0'); } catch (e) {}
          }
        },

        onEnter: function () { this.hovered = true; },
        onLeave: function () { this.hovered = false; }
      };
    });

    /* ── Table expand row ────────────────────────────────────────────────── */
    // El panel es el <tr> hermano siguiente (no puede anidarse dentro del trigger).
    Alpine.data('uikitExpandRow', function () {
      return {
        open: false,

        toggle: function () {
          var panel = this.$root.nextElementSibling;
          if (!panel || !panel.hasAttribute('data-expand-panel')) return;
          var content = panel.querySelector('[data-expand-content]');
          if (this.open) {
            if (content) {
              content.style.animation = 'expand-out 0.15s ease forwards';
              setTimeout(function () {
                panel.classList.add('hidden');
                content.style.animation = '';
              }, 140);
            } else {
              panel.classList.add('hidden');
            }
            this.open = false;
          } else {
            panel.classList.remove('hidden');
            this.open = true;
          }
        }
      };
    });

    /* ── Toasts (django.contrib.messages) ────────────────────────────────── */
    // CSS hooks: .toast-item / .toast-leaving
    Alpine.data('uikitToasts', function (autoDismiss) {
      var AUTO = autoDismiss || 4500;
      return {
        init: function () {
          var self = this;
          Array.prototype.forEach.call(
            this.$root.querySelectorAll('[data-toast]'),
            function (el, i) {
              setTimeout(function () { self.dismiss(el); }, AUTO + i * 200);
            }
          );
        },

        dismiss: function (el) {
          if (!el || el.dataset.toastDismissing) return;
          el.dataset.toastDismissing = '1';
          var region = this.$root;
          el.classList.add('toast-leaving');
          el.addEventListener('animationend', function () {
            el.remove();
            if (!region.querySelector('[data-toast]')) region.remove();
          }, { once: true });
        },

        onClick: function (e) {
          var toast = e.target.closest('[data-toast]');
          if (toast) this.dismiss(toast);
        }
      };
    });

    /* ── Datepicker ──────────────────────────────────────────────────────── */
    var DP_MONTHS = ['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre'];
    var DP_WDAYS  = ['Lu','Ma','Mi','Ju','Vi','Sá','Do'];

    function dpPad(n)      { return n < 10 ? '0' + n : n; }
    function dpToISO(d)    { return d.getFullYear() + '-' + dpPad(d.getMonth() + 1) + '-' + dpPad(d.getDate()); }
    function dpToDisplay(d){ return d.getDate() + ' ' + DP_MONTHS[d.getMonth()].slice(0, 3).toLowerCase() + '. ' + d.getFullYear(); }
    function dpFromISO(s)  { var p = s.split('-'); return p.length === 3 ? new Date(+p[0], +p[1] - 1, +p[2]) : null; }
    function dpSameDay(a,b){ return a && b && a.getFullYear() === b.getFullYear() && a.getMonth() === b.getMonth() && a.getDate() === b.getDate(); }

    Alpine.data('uikitDatepicker', function () {
      return {
        isOpen: false,
        selected: null,
        view: null,

        init: function () {
          this.view = new Date();
          this.view.setDate(1);
          var hidden = this.$refs.hidden;
          if (hidden && hidden.value) {
            var d = dpFromISO(hidden.value);
            if (d) {
              this.selected = d;
              this.view = new Date(d.getFullYear(), d.getMonth(), 1);
              this.$refs.display.value = dpToDisplay(d);
            }
          }
        },

        buildGrid: function () {
          var y = this.view.getFullYear(), m = this.view.getMonth();
          var today = new Date(); today.setHours(0, 0, 0, 0);
          var first = new Date(y, m, 1), last = new Date(y, m + 1, 0);
          var startDow = (first.getDay() + 6) % 7; // lunes = 0

          var h = '<div class="w-[280px] p-2">';
          h += '<div class="flex items-center justify-between mb-2 px-1">';
          h += '<button type="button" data-dp-prev class="p-1.5 rounded-md hover:bg-accent text-muted-foreground hover:text-foreground transition-colors">'
             + '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg>'
             + '</button>';
          h += '<span class="text-sm font-semibold">' + DP_MONTHS[m] + ' ' + y + '</span>';
          h += '<button type="button" data-dp-next class="p-1.5 rounded-md hover:bg-accent text-muted-foreground hover:text-foreground transition-colors">'
             + '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg>'
             + '</button>';
          h += '</div>';

          h += '<div class="grid grid-cols-7 mb-1">';
          DP_WDAYS.forEach(function (d) {
            h += '<div class="text-center text-xs text-muted-foreground font-medium py-1">' + d + '</div>';
          });
          h += '</div>';

          h += '<div class="grid grid-cols-7 gap-0.5">';
          for (var i = 0; i < startDow; i++) h += '<div></div>';
          for (var day = 1; day <= last.getDate(); day++) {
            var date = new Date(y, m, day);
            var sel = dpSameDay(date, this.selected);
            var tod = dpSameDay(date, today);
            var cls = 'h-8 w-full rounded-md text-sm transition-colors ';
            if (sel)      cls += 'bg-primary text-primary-foreground hover:bg-primary/90 font-medium';
            else if (tod) cls += 'bg-accent text-accent-foreground font-semibold hover:bg-accent/80';
            else          cls += 'hover:bg-accent text-foreground';
            h += '<button type="button" class="' + cls + '" data-dp-day="' + dpToISO(date) + '">' + day + '</button>';
          }
          h += '</div></div>';
          return h;
        },

        render: function () { this.$refs.popup.innerHTML = this.buildGrid(); },

        toggle: function () { this.isOpen ? this.close() : this.open(); },

        open: function () {
          var popup = this.$refs.popup;
          var rect = this.$root.getBoundingClientRect();
          if (rect.bottom + 290 > window.innerHeight && rect.top > 290) {
            popup.style.bottom = 'calc(100% + 4px)'; popup.style.top = '';
          } else {
            popup.style.top = 'calc(100% + 4px)'; popup.style.bottom = '';
          }
          this.render();
          popup.classList.remove('hidden');
          this.isOpen = true;
        },

        close: function () {
          this.$refs.popup.classList.add('hidden');
          this.isOpen = false;
        },

        // Delegación de clicks dentro del popup (prev / next / día)
        onPopupClick: function (e) {
          e.stopPropagation();
          if (e.target.closest('[data-dp-prev]')) {
            this.view.setMonth(this.view.getMonth() - 1); this.render(); return;
          }
          if (e.target.closest('[data-dp-next]')) {
            this.view.setMonth(this.view.getMonth() + 1); this.render(); return;
          }
          var dayBtn = e.target.closest('[data-dp-day]');
          if (dayBtn) {
            var d = dpFromISO(dayBtn.dataset.dpDay);
            this.selected = d;
            this.$refs.display.value = dpToDisplay(d);
            if (this.$refs.hidden) this.$refs.hidden.value = dpToISO(d);
            this.$refs.display.dispatchEvent(new Event('change', { bubbles: true }));
            this.close();
          }
        }
      };
    });

    /* ── Calendar ────────────────────────────────────────────────────────── */
    // Tooltip retardado por celda + clicks en días cliqueables.
    // Emite: uikit-calendar-day {date} · (la navegación se emite desde el template)
    Alpine.data('uikitCalendar', function () {
      return {
        tipVisible: false,
        tipLabel: '',
        tipDetail: '',
        _tipTimer: null,
        _tipCell: null,

        onCellEnter: function (e) {
          var cell = e.target.closest('[data-cal-day]');
          if (!cell || !cell.dataset.label || cell === this._tipCell) return;
          this._clearTimer();
          this._tipCell = cell;
          var self = this;
          this._tipTimer = setTimeout(function () { self._showTip(cell); }, 350);
        },

        onCellLeave: function (e) {
          var cell = e.target.closest('[data-cal-day]');
          if (!cell) return;
          if (e.relatedTarget && cell.contains(e.relatedTarget)) return;
          this._clearTimer();
          this._tipCell = null;
          this.tipVisible = false;
        },

        _showTip: function (cell) {
          this.tipLabel = cell.dataset.label || '';
          this.tipDetail = cell.dataset.detail || '';
          this.tipVisible = true;
          var self = this;
          this.$nextTick(function () {
            var tip = self.$refs.tip;
            if (!tip) return;
            var top = cell.offsetTop - tip.offsetHeight - 6;
            // Si no cabe arriba, mostrar debajo de la celda
            if (top < 0) top = cell.offsetTop + cell.offsetHeight + 6;
            tip.style.left = (cell.offsetLeft + cell.offsetWidth / 2) + 'px';
            tip.style.top = top + 'px';
          });
        },

        _clearTimer: function () {
          if (this._tipTimer) { clearTimeout(this._tipTimer); this._tipTimer = null; }
        },

        onCellClick: function (e) {
          var cell = e.target.closest('[data-cal-day]');
          if (!cell || cell.dataset.clickable !== 'true') return;
          if (cell.dataset.url) { window.location.href = cell.dataset.url; return; }
          this.$dispatch('uikit-calendar-day', { date: cell.dataset.calDay });
        }
      };
    });

    /* ── Rich textarea (TinyMCE, lazy-load) ──────────────────────────────── */
    var TOOLBARS = {
      minimal:  'bold italic',
      basic:    'bold italic underline | bullist numlist | undo redo',
      standard: 'bold italic underline strikethrough | bullist numlist blockquote | link | undo redo | wordcount',
      full:     'bold italic underline strikethrough | bullist numlist blockquote | link | table | code | undo redo | wordcount'
    };
    var tinymceLoading = false;
    var tinymceQueue = [];

    function withTinyMCE(baseUrl, fn) {
      if (window.tinymce) { fn(); return; }
      tinymceQueue.push(fn);
      if (tinymceLoading) return;
      tinymceLoading = true;
      var s = document.createElement('script');
      s.src = baseUrl + '/tinymce.min.js';
      s.onload = function () {
        tinymceQueue.splice(0).forEach(function (f) { f(); });
      };
      document.head.appendChild(s);
    }

    Alpine.data('uikitRichTextarea', function (cfg) {
      cfg = cfg || {};
      return {
        editor: null,

        init: function () {
          var self = this;
          var isDark = document.documentElement.classList.contains('dark');
          withTinyMCE(cfg.baseUrl, function () {
            window.tinymce.init({
              target:      self.$el,
              height:      cfg.height || 300,
              menubar:     false,
              statusbar:   true,
              toolbar:     TOOLBARS[cfg.toolbar] || TOOLBARS.standard,
              plugins:     ['lists', 'link', 'autolink', 'wordcount'],
              base_url:    cfg.baseUrl,
              suffix:      '.min',
              skin:        isDark ? 'oxide-dark' : 'oxide',
              content_css: isDark ? 'dark' : 'default',
              promotion:   false,
              branding:    false
            }).then(function (editors) { self.editor = editors[0] || null; });
          });
        },

        destroy: function () {
          if (this.editor) { this.editor.remove(); this.editor = null; }
        }
      };
    });
  });
})();
