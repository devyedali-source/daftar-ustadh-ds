/*
 * «تحريراتي»: تحويل ما يكتبه الأستاذ إلى ورقة منظمة (رأسية، نص، معادلات، جداول، منحنيات، صور، طابع).
 * الكتابة:
 *   # Exercice 1 || (4 points)      عنوان تمرين، وما بعد || يظهر في الطرف الآخر
 *   > Données : g = 10 m/s²         سطر في إطار
 *   $\frac{1}{2}$  و  $$...$$          معادلة داخل السطر / في سطر مستقل (KaTeX، و\ce{} للكيمياء)
 *   | x | -∞ | 0 | +∞ |              جدول (السطر الأول عناوين)
 *   [[courbe: f(x)=x^2-1 ; g(x)=2x ; x=-3..3 ; y=-2..8]]   منحنى
 *   [[img:ID]]  أو  [[img:ID|50]]    صورة (عرض 50%)
 *   **عريض**  __مسطر__   ﴿نص قرآني﴾ بخط المصحف
 *   [[قرآن: 24:1-3]]                 آيات من المصحف (رواية حفص) بخط المصحف ومشكولة، يجلبها التطبيق
 *   صدر البيت *** عجز البيت           بيت شعر
 *   [[سطور: 3]]                       سطور منقطة للإجابة
 *   [[نص]] ... [[/نص]]                نص مرقّم الأسطر (كل 5 أسطر)
 *   ^ سطر                             سطر في الوسط
 *   [[صفحة]]                          صفحة جديدة
 */
(function () {
  "use strict";
  var D = window.DOC || {};

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  /* نص سطر: يحمي المعادلات $...$ من التنسيق، ثم ** و __ */
  function inline(s) {
    var out = "";
    var re = /\$\$[\s\S]+?\$\$|\$[^$]+?\$/g, m, last = 0;
    while ((m = re.exec(s)) !== null) {
      out += fmt(s.slice(last, m.index));
      out += '<span class="' + (m[0].charAt(1) === "$" ? "dmath" : "math") + '">' + esc(m[0]) + "</span>";
      last = m.index + m[0].length;
    }
    out += fmt(s.slice(last));
    return out;
  }
  // نص قرآني منسوخ بترميز خط مجمع الملك فهد: علامات التنوين المتتابع بالرموز القياسية ليعرضها خط المصحف
  function qfix(q) { return q.replace(/\u0656/g, "\u08F2").replace(/\u0657/g, "\u08F0").replace(/\u065E/g, "\u08F1"); }
  function fmt(t) {
    return esc(t).replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>").replace(/__([^_]+)__/g, "<u>$1</u>")
      .replace(/﴿([^﴾]*)﴾/g, function (_, q) { return '<span class="qr">﴿' + qfix(q) + "﴾</span>"; });
  }

  /* ---------- المنحنيات ---------- */
  var FN = { sin: Math.sin, cos: Math.cos, tan: Math.tan, ln: Math.log, log: function (v) { return Math.log(v) / Math.LN10; },
    exp: Math.exp, sqrt: Math.sqrt, abs: Math.abs, arctan: Math.atan, E: function (v) { return Math.floor(v); } };

  function tokenize(src) {
    var s = src.replace(/\s+/g, "").replace(/²/g, "^2").replace(/³/g, "^3").replace(/√/g, "sqrt").replace(/π/g, "pi")
      .replace(/×|·/g, "*").replace(/÷/g, "/").replace(/−/g, "-").replace(/,/g, ".");
    var t = [], i = 0;
    while (i < s.length) {
      var c = s[i], m;
      if ((m = /^\d+(\.\d+)?/.exec(s.slice(i)))) { t.push({ k: "n", v: parseFloat(m[0]) }); i += m[0].length; continue; }
      if ((m = /^(sqrt|arctan|sin|cos|tan|ln|log|exp|abs|pi|E|e|x)/.exec(s.slice(i)))) {
        var w = m[0];
        if (w === "x") t.push({ k: "x" });
        else if (w === "pi") t.push({ k: "n", v: Math.PI });
        else if (w === "e") t.push({ k: "n", v: Math.E });
        else t.push({ k: "f", v: w });
        i += w.length; continue;
      }
      if ("+-*/^()|".indexOf(c) >= 0) { t.push({ k: c }); i++; continue; }
      throw new Error("?" + c);
    }
    // الضرب الضمني: 2x ، 3(x+1) ، x(x+1) ، )( ، 2sin(x)
    var o = [];
    for (var j = 0; j < t.length; j++) {
      var a = o[o.length - 1], b = t[j];
      if (a && (a.k === "n" || a.k === "x" || a.k === ")") && (b.k === "n" || b.k === "x" || b.k === "(" || b.k === "f")) o.push({ k: "*" });
      o.push(b);
    }
    return o;
  }
  function compile(src) {
    var t = tokenize(src), p = 0;
    function peek() { return t[p]; }
    function eat(k) { if (!t[p] || t[p].k !== k) throw new Error("expected " + k); p++; }
    // كل عملية في دالة مستقلة (var في الحلقة مشترك بين الدورات في JavaScript)
    function bin(op, a, b) {
      if (op === "+") return function (x) { return a(x) + b(x); };
      if (op === "-") return function (x) { return a(x) - b(x); };
      if (op === "*") return function (x) { return a(x) * b(x); };
      return function (x) { return a(x) / b(x); };
    }
    function expr() {
      var f = term();
      while (peek() && (peek().k === "+" || peek().k === "-")) { var op = t[p++].k; f = bin(op, f, term()); }
      return f;
    }
    function term() {
      var f = unary();
      while (peek() && (peek().k === "*" || peek().k === "/")) { var op = t[p++].k; f = bin(op, f, unary()); }
      return f;
    }
    function unary() {
      if (peek() && peek().k === "-") { p++; return neg(unary()); }
      if (peek() && peek().k === "+") { p++; return unary(); }
      return power();
    }
    function neg(g) { return function (x) { return -g(x); }; }
    function pow(b, e) {
      return function (x) {
        var v = b(x), q = e(x);
        // جذر فردي لعدد سالب: x^(1/3) معرّفة
        if (v < 0 && Math.abs(q - Math.round(q)) > 1e-9) { var r = 1 / q; if (Math.abs(r - Math.round(r)) < 1e-9 && Math.round(r) % 2) return -Math.pow(-v, q); }
        return Math.pow(v, q);
      };
    }
    function konst(v) { return function () { return v; }; }
    function call(fn, arg) { return function (x) { return fn(arg(x)); }; }
    function absf(g) { return function (x) { return Math.abs(g(x)); }; }
    function power() {
      var b = atom();
      if (peek() && peek().k === "^") { p++; return pow(b, unary()); }
      return b;
    }
    function atom() {
      var k = peek();
      if (!k) throw new Error("end");
      if (k.k === "n") { p++; return konst(k.v); }
      if (k.k === "x") { p++; return function (x) { return x; }; }
      if (k.k === "(") { p++; var f = expr(); eat(")"); return f; }
      if (k.k === "|") { p++; var g = expr(); eat("|"); return absf(g); }
      if (k.k === "f") {
        p++; var fn = FN[k.v], arg;
        if (peek() && peek().k === "(") { p++; arg = expr(); eat(")"); } else arg = power();
        return call(fn, arg);
      }
      throw new Error("?");
    }
    var f = expr();
    if (p < t.length) throw new Error("trailing");
    return f;
  }

  function niceStep(span) {
    var raw = span / 10, pow = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10)), n = raw / pow;
    return (n < 1.5 ? 1 : n < 3 ? 2 : n < 7 ? 5 : 10) * pow;
  }

  function plot(spec) {
    var fns = [], xr = [-5, 5], yr = null, pts = [], asy = [];
    spec.split(";").forEach(function (part) {
      var s = part.trim(); if (!s) return;
      var m;
      // نقاط مسماة: pts=A(1,2) B(0,-1)
      if ((m = /^(?:pts|points|نقاط)\s*=(.*)$/i.exec(s))) {
        var re = /([A-Za-z][\w']*)\s*\(\s*(-?[\d.]+)\s*[,|]\s*(-?[\d.]+)\s*\)/g, pm;
        while ((pm = re.exec(m[1])) !== null) pts.push({ n: pm[1], x: num(pm[2]), y: num(pm[3]) });
        return;
      }
      // مقاربات: asy=x=1, y=2, y=2x+1
      if ((m = /^(?:asy|asymptotes?|مقاربات)\s*=(.*)$/i.exec(s))) {
        m[1].split(",").forEach(function (a) {
          var am, t2 = a.trim();
          if ((am = /^x\s*=\s*(-?[\d.]+)$/i.exec(t2))) asy.push({ v: num(am[1]) });
          else if ((am = /^y\s*=(.+)$/i.exec(t2))) asy.push({ f: compile(am[1]) });
        });
        return;
      }
      if ((m = /^x\s*[=:∈]\s*\[?\s*(-?[\d.,]+)\s*(?:\.\.|;|à|to)\s*(-?[\d.,]+)\s*\]?$/i.exec(s))) { xr = [num(m[1]), num(m[2])]; return; }
      if ((m = /^y\s*[=:∈]\s*\[?\s*(-?[\d.,]+)\s*(?:\.\.|;|à|to)\s*(-?[\d.,]+)\s*\]?$/i.exec(s))) { yr = [num(m[1]), num(m[2])]; return; }
      if ((m = /^([A-Za-z]\w*)\s*\(\s*x\s*\)\s*=(.+)$/.exec(s))) fns.push({ name: m[1], f: compile(m[2]) });
      else if ((m = /^y\s*=(.+)$/.exec(s))) fns.push({ name: "", f: compile(m[1]) });
      else fns.push({ name: "", f: compile(s) });
    });
    if (!fns.length) throw new Error("no function");
    if (!(xr[1] > xr[0])) throw new Error("x");
    var N = 600, data = fns.map(function (F) {
      var pts = [];
      for (var i = 0; i <= N; i++) { var x = xr[0] + (xr[1] - xr[0]) * i / N, y; try { y = F.f(x); } catch (e) { y = NaN; } pts.push([x, y]); }
      return pts;
    });
    if (!yr) {
      var ys = [];
      data.forEach(function (pp) { pp.forEach(function (q) { if (isFinite(q[1])) ys.push(q[1]); }); });
      pts.forEach(function (q) { ys.push(q.y); });
      ys.sort(function (a, b) { return a - b; });
      if (!ys.length) throw new Error("y");
      var lo = ys[Math.floor(ys.length * 0.03)], hi = ys[Math.ceil(ys.length * 0.97) - 1];
      lo = Math.min(lo, 0); hi = Math.max(hi, 0);
      if (hi - lo < 1e-9) { lo -= 1; hi += 1; }
      var pad = (hi - lo) * 0.08; yr = [Math.floor(lo - pad), Math.ceil(hi + pad)];
    }
    var W = 440, H = Math.max(220, Math.min(440, Math.round(W * (yr[1] - yr[0]) / (xr[1] - xr[0])))), L = 14, T = 10, R = 14, B = 14;
    function X(x) { return L + (x - xr[0]) / (xr[1] - xr[0]) * (W - L - R); }
    function Y(y) { return T + (yr[1] - y) / (yr[1] - yr[0]) * (H - T - B); }
    var sx = niceStep(xr[1] - xr[0]), sy = niceStep(yr[1] - yr[0]), g = "";
    g += '<rect x="0" y="0" width="' + W + '" height="' + H + '" fill="#fff"/>';
    for (var gx = Math.ceil(xr[0] / sx) * sx; gx <= xr[1] + 1e-9; gx += sx)
      g += '<line x1="' + X(gx) + '" y1="' + T + '" x2="' + X(gx) + '" y2="' + (H - B) + '" stroke="#bbb" stroke-width="0.6"/>';
    for (var gy = Math.ceil(yr[0] / sy) * sy; gy <= yr[1] + 1e-9; gy += sy)
      g += '<line x1="' + L + '" y1="' + Y(gy) + '" x2="' + (W - R) + '" y2="' + Y(gy) + '" stroke="#bbb" stroke-width="0.6"/>';
    var ox = Math.min(Math.max(0, xr[0]), xr[1]), oy = Math.min(Math.max(0, yr[0]), yr[1]);
    g += '<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#000"/></marker></defs>';
    g += '<line x1="' + L + '" y1="' + Y(oy) + '" x2="' + (W - R + 6) + '" y2="' + Y(oy) + '" stroke="#000" stroke-width="1.2" marker-end="url(#ar)"/>';
    g += '<line x1="' + X(ox) + '" y1="' + (H - B) + '" x2="' + X(ox) + '" y2="' + (T - 6) + '" stroke="#000" stroke-width="1.2" marker-end="url(#ar)"/>';
    function lab(v) { var r = Math.round(v * 1000) / 1000; return String(r).replace("-", "−"); }
    for (gx = Math.ceil(xr[0] / sx) * sx; gx <= xr[1] + 1e-9; gx += sx) if (Math.abs(gx - ox) > 1e-9)
      g += '<text x="' + X(gx) + '" y="' + (Y(oy) + 12) + '" font-size="10" text-anchor="middle" fill="#000">' + lab(gx) + "</text>";
    for (gy = Math.ceil(yr[0] / sy) * sy; gy <= yr[1] + 1e-9; gy += sy) if (Math.abs(gy - oy) > 1e-9)
      g += '<text x="' + (X(ox) - 4) + '" y="' + (Y(gy) + 3.5) + '" font-size="10" text-anchor="end" fill="#000">' + lab(gy) + "</text>";
    g += '<text x="' + (X(ox) - 4) + '" y="' + (Y(oy) + 12) + '" font-size="10" text-anchor="end" fill="#000">O</text>';
    g += '<text x="' + (W - R) + '" y="' + (Y(oy) - 5) + '" font-size="11" font-style="italic" fill="#000">x</text>';
    g += '<text x="' + (X(ox) + 6) + '" y="' + (T + 4) + '" font-size="11" font-style="italic" fill="#000">y</text>';
    g += '<clipPath id="cp"><rect x="' + L + '" y="' + T + '" width="' + (W - L - R) + '" height="' + (H - T - B) + '"/></clipPath>';
    var span = yr[1] - yr[0];
    data.forEach(function (pts, k) {
      var d = "", pen = false, prev = null;
      pts.forEach(function (q) {
        var ok = isFinite(q[1]) && Math.abs(q[1]) < 1e6;
        if (ok && prev !== null && Math.abs(q[1] - prev) > span * 3) pen = false;   // قفزة: خط مقارب عمودي
        if (!ok) { pen = false; prev = null; return; }
        d += (pen ? "L" : "M") + X(q[0]).toFixed(2) + "," + Y(Math.max(Math.min(q[1], yr[1] + span), yr[0] - span)).toFixed(2);
        pen = true; prev = q[1];
      });
      g += '<path d="' + d + '" fill="none" stroke="#000" stroke-width="' + (k === 0 ? 2 : 1.6) + '"' +
        (k === 1 ? ' stroke-dasharray="6 4"' : k === 2 ? ' stroke-dasharray="2 3"' : "") + ' clip-path="url(#cp)"/>';
      // اسم المنحنى (Cf) قرب نقطة داخل المجال
      var name = fns[k].name ? "C" + fns[k].name : "";
      if (name) for (var j = Math.floor(N * (0.82 - 0.12 * k)); j > 0; j--) {
        var q = pts[j];
        if (isFinite(q[1]) && q[1] > yr[0] && q[1] < yr[1]) {
          g += '<text x="' + (X(q[0]) + 4) + '" y="' + (Y(q[1]) - 6) + '" font-size="12" font-style="italic" font-weight="bold" fill="#000">' +
            'C<tspan font-size="9" dy="3">' + esc(fns[k].name) + "</tspan></text>";
          break;
        }
      }
    });
    asy.forEach(function (a) {
      if (a.v !== undefined) { if (a.v > xr[0] && a.v < xr[1]) g += '<line x1="' + X(a.v) + '" y1="' + T + '" x2="' + X(a.v) + '" y2="' + (H - B) + '" stroke="#000" stroke-width="1.1" stroke-dasharray="5 4"/>'; }
      else {
        var d2 = "", first = true;
        for (var i2 = 0; i2 <= 60; i2++) { var xx = xr[0] + (xr[1] - xr[0]) * i2 / 60, yy = a.f(xx);
          if (!isFinite(yy)) { first = true; continue; }
          d2 += (first ? "M" : "L") + X(xx).toFixed(2) + "," + Y(yy).toFixed(2); first = false; }
        g += '<path d="' + d2 + '" fill="none" stroke="#000" stroke-width="1.1" stroke-dasharray="5 4" clip-path="url(#cp)"/>';
      }
    });
    pts.forEach(function (q) {
      if (q.x < xr[0] || q.x > xr[1] || q.y < yr[0] || q.y > yr[1]) return;
      g += '<circle cx="' + X(q.x) + '" cy="' + Y(q.y) + '" r="3" fill="#000"/>' +
        '<text x="' + (X(q.x) + 5) + '" y="' + (Y(q.y) - 6) + '" font-size="12" font-weight="bold" fill="#000">' + esc(q.n) + "</text>";
    });
    return '<svg xmlns="http://www.w3.org/2000/svg" direction="ltr" viewBox="0 0 ' + W + " " + H + '" width="' + W + '" height="' + H + '">' + g + "</svg>";
  }
  function num(s) { return parseFloat(String(s).replace(",", ".")); }

  /* ---------- القرآن الكريم ---------- */
  // الآيات يضعها التطبيق في DOC.quran من نص المصحف المحفوظ فيه (لا يكتبها الأستاذ بيده)
  function quran(su, a1, a2, raw) {
    var Q = (D.quran || {})[su + ":" + a1 + "-" + a2];
    if (!Q || !Q.v || !Q.v.length) return '<p class="err">' + esc(raw) + "</p>";
    var h = '<div class="quran"><span class="br">﴿</span>';
    Q.v.forEach(function (v) { h += esc(v.t) + ' <span class="an">' + v.a + "</span> "; });
    h += '<span class="br">﴾</span><span class="ref">[' + esc(Q.s) + ": " + (a1 === a2 ? a1 : a1 + " - " + a2) + "]</span></div>";
    return h;
  }

  /* ---------- النص كله ---------- */
  function body(src) {
    var lines = String(src || "").replace(/\r/g, "").split("\n"), out = [], i = 0;
    while (i < lines.length) {
      var ln = lines[i], tr = ln.trim(), m;
      if (/^\|.*\|$/.test(tr)) {
        var rows = [];
        while (i < lines.length && /^\|.*\|$/.test(lines[i].trim())) { rows.push(lines[i].trim()); i++; }
        rows = rows.filter(function (r) { return !/^\|[\s:|-]+\|$/.test(r); });   // سطر الفصل --- إن كتبه
        var h = "<table>";
        rows.forEach(function (r, k) {
          var cells = r.slice(1, -1).split("|");
          h += "<tr>" + cells.map(function (c) { return (k === 0 ? "<th>" : "<td>") + inline(c.trim()) + (k === 0 ? "</th>" : "</td>"); }).join("") + "</tr>";
        });
        out.push(h + "</table>");
        continue;
      }
      // نص مرقّم الأسطر
      if (/^\[\[\s*(نص|texte|text)\s*\]\]$/i.test(tr)) {
        i++;
        var rowsT = [], n = 0;
        while (i < lines.length && !/^\[\[\s*\/\s*(نص|texte|text)\s*\]\]$/i.test(lines[i].trim())) {
          var l2 = lines[i]; i++;
          if (!l2.trim()) { rowsT.push('<div class="gap" style="height:8px"></div>'); continue; }
          n++;
          rowsT.push("<div>" + (n % 5 === 0 ? '<span class="ln">' + n + "</span>" : "") + inline(l2) + "</div>");
        }
        i++;
        out.push('<div class="ntext">' + rowsT.join("") + "</div>");
        continue;
      }
      i++;
      if (!tr) { out.push('<p class="gap"></p>'); continue; }
      if ((m = /^\[\[\s*(?:قرآن|القرآن|coran|quran)\s*:\s*(\d+)\s*:\s*(\d+)(?:\s*-\s*(\d+))?\s*\]\]$/i.exec(tr))) {
        out.push(quran(+m[1], +m[2], m[3] ? +m[3] : +m[2], tr));
        continue;
      }
      if ((m = /^\[\[\s*(?:سطور|lignes|lines)\s*:\s*(\d+)\s*\]\]$/i.exec(tr))) {
        var k2 = Math.min(40, +m[1]), ls = "";
        for (var q2 = 0; q2 < k2; q2++) ls += "<div></div>";
        out.push('<div class="lines">' + ls + "</div>");
        continue;
      }
      if (/^\[\[\s*(?:صفحة|page)\s*\]\]$/i.test(tr)) { out.push('<div class="pbreak"></div>'); continue; }
      if (tr.indexOf("***") > 0) {
        var hs = tr.split("***");
        out.push('<div class="bayt"><span>' + inline(hs[0].trim()) + "</span><span>" + inline(hs.slice(1).join(" ").trim()) + "</span></div>");
        continue;
      }
      if ((m = /^\^\s*(.*)$/.exec(tr))) { out.push('<p class="c">' + inline(m[1]) + "</p>"); continue; }
      if ((m = /^\[\[\s*(?:courbe|curve|منحنى)\s*:(.+)\]\]$/i.exec(tr))) {
        try { out.push('<div class="fig">' + plot(m[1]) + "</div>"); }
        catch (e) { out.push("<p class=\"err\">" + esc(tr) + " " + esc(e.message) + "</p>"); }
        continue;
      }
      if ((m = /^\[\[\s*img\s*:\s*([\w-]+)\s*(?:\|\s*(\d+))?\s*\]\]$/i.exec(tr))) {
        var b64 = (D.images || {})[m[1]];
        if (b64) out.push('<div class="fig"><img src="data:image/jpeg;base64,' + b64 + '" style="width:' + (m[2] ? Math.min(100, +m[2]) : 60) + '%"/></div>');
        continue;
      }
      if ((m = /^#\s*(.*)$/.exec(tr))) {
        var pr = m[1].split("||");
        out.push("<h3><span>" + inline(pr[0].trim()) + "</span>" + (pr[1] ? '<span class="r">' + inline(pr[1].trim()) + "</span>" : "") + "</h3>");
        continue;
      }
      if ((m = /^>\s*(.*)$/.exec(tr))) { out.push('<div class="box">' + inline(m[1]) + "</div>"); continue; }
      out.push("<p>" + inline(ln) + "</p>");
    }
    return out.join("");
  }

  function header() {
    var h = D.head || {}, L = D.labels || {};
    var title = D.title ? esc(D.title) : esc(D.typeLabel || "");
    var r2 = [];
    if (h.teacher) r2.push("<div><b>" + esc(L.teacher) + "</b> " + esc(h.teacher) + "</div>");
    if (D.subject) r2.push("<div><b>" + esc(L.subject) + "</b> " + esc(D.subject) + "</div>");
    if (h.duration) r2.push("<div><b>" + esc(L.duration) + "</b> " + esc(h.duration) + "</div>");
    if (h.date) r2.push("<div>" + esc(h.date) + "</div>");
    return '<div class="head"><div class="r1"><div class="school">' + esc(h.school || "") + "</div>" +
      '<div class="ttl">' + (D.title && D.typeLabel ? "<small>" + esc(D.typeLabel) + "</small>" : "") + title + "</div>" +
      '<div class="cls">' + (h.cls ? esc(L.cls) + " " + esc(h.cls) : "") + "</div></div>" +
      (r2.length ? '<div class="r2">' + r2.join("") + "</div>" : "") + "</div>";
  }

  function stamp() {
    var s = D.stamp || [];
    if (!s.length) return "";
    return '<div class="end"><div class="sig">' + esc(D.signature || "") + '</div><div class="stamp">' +
      s.map(function (t) { return "<div>" + esc(t) + "</div>"; }).join("") + "</div></div>";
  }

  var root = document.getElementById("doc");
  root.innerHTML = '<div class="page">' + header() + '<div class="body">' + body(D.body) + "</div>" + stamp() + "</div>";
  try {
    renderMathInElement(root, {
      delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }],
      throwOnError: false, strict: "ignore"
    });
  } catch (e) {}
  function done() { try { if (window.Bridge) window.Bridge.ready(); } catch (e) {} }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { setTimeout(done, 60); });
  else setTimeout(done, 300);
})();
