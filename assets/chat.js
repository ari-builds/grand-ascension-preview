/* Grand Ascension - Golden Ascension chat widget
   Knowledge base + visitor screener. No backend, no API keys, all client-side.
   Professional tone: answers what it knows, says so when it does not. */
(function () {
  "use strict";

  var PHONE_DISPLAY = "(617) 639-7975";
  var PHONE_TEL = "tel:+16176397975";
  var KEYWORD_DISPLAY = "617-639-7975";
  var KEYWORD_SMS = "sms:+16176397975?&body=CREDIT";

  /* Full-AI mode: leave "" to use the built-in knowledge base only. Set it to
     the Grand Ascension /site-chat endpoint, e.g.
     "https://your-bot.onrender.com/site-chat", to pass messages to the AI
     brain. If the endpoint is unreachable, we fall back to the local brain. */
  var CHAT_ENDPOINT = "https://superagent-bd01ce0e.base44.app/functions/siteChat";
  var BOOK = "https://calendly.com/grandascensionllc/30min";
  var EMAIL = "grandascensionllc@gmail.com";

var TOPICS = ["Packages", "What can be disputed", "How long does it take?", "Tradelines & building", "Our story", "Book a consult"];

  var FAQ = [
    {
      keys: ["tradeline", "tradelines", "authorized user", "authorized user tradeline", "credit builder", "builder loan", "secured card", "high limit", "high limits", "bank relationship", "relationship with the bank", "relationship with my bank", "funding", "building", "rebuild credit", "line of credit"],
      reply:
        "Repair cleans up your report. Building keeps it up. Alongside disputes, Jelinsky helps clients find the right pieces to grow:\n\n- New tradelines picked to fit your credit profile\n- Credit builder loans and credit cards\n- Authorized user tradelines that suit your goals\n- How to manage high limits responsibly\n- How to build a relationship with your bank so they offer even higher limits over time\n\nIt all starts with the free 30-minute consult, where we look at your report and match a building plan to it:",
      link: BOOK,
      linkLabel: "Book Free Consultation",
    },
    {
      keys: ["pricing", "price", "cost", "how much", "package", "packages", "fee", "pay", "plan"],
reply:
        "Three packages, each for a different stage:\n\n- Starter / Credit Analysis\n- Fresh Start Package / Dispute\n- Complete Premium Package / Full program\n\nNo upfront payment on any package. The order is set by law: you get the free review and the written plan first, and payment is due after the dispute work is complete and you have your final summary report. If your score starts below 600 and our work does not get it to at least 600, you do not pay at all.\n\nJelinsky goes over exact pricing on your free consultation. Tap a package for the full breakdown, or text the word CREDIT and a consultant helps you pick right in your text thread:",
    },
    {
      keys: ["what can", "fix", "remove", "negative", "late", "payment", "collection", "repo", "closed", "inquiry", "hard", "challenge", "dispute", "disputes", "scratch"],
      reply:
        "We build personal dispute strategies for the items holding your score down:\n- Late payments\n- Collections and past-due accounts\n- Repossessions\n- Closed accounts\n- Hard inquiries (up to 10 removed on the Fresh Start package)\n\nStart free to see what can be challenged on your report.",
    },
    {
      keys: ["process", "how it works", "how does", "steps", "step", "start process", "begin"],
      reply:
        "Here is how it works:\n1. Free 30-minute consultation. We go over your report and goals.\n2. Credit analysis and a personal dispute strategy, item by item.\n3. We run dispute rounds with debt validation letters and you follow your written improvement plan.\n\nYou can start with the free consult at no cost.",
      link: BOOK,
      linkLabel: "Book Free Consultation",
    },
    {
      keys: ["how long", "long does", "time", "weeks", "months", "when", "timeline"],
      reply:
        "Time depends on how many items are on your report and how the bureaus respond. Disputes run in rounds, and early movement usually shows in the first few weeks. Your written plan lays out the timeline for your specific report.",
    },
    {
      keys: ["book", "schedule", "appointment", "calendar", "reserve", "pick a time", "consult"],
      reply: "Great. Book your free 30-minute consultation here:",
      link: BOOK,
      linkLabel: "Book Free Consultation",
    },
    {
      keys: ["text", "creditsms", "sms", "message", "keyword"],
      reply:
        "Text the word CREDIT to " + KEYWORD_DISPLAY + " and we reach out with your free 30-minute consultation.",
    },
    {
      keys: ["free", "30 minute", "30-min", "30 min", "cost anything", "free consult"],
      reply: "Yes, the first 30-minute consultation is free. We review your report together and lay out exactly what can be challenged. Book a time:",
      link: BOOK,
      linkLabel: "Book Free Consultation",
    },
    {
      keys: ["email", "mail"],
      reply: "Email us anytime at " + EMAIL + ".",
    },
    {
      keys: ["phone", "call", "number", "contact", "reach", "human", "person", "talk"],
      reply: "Call or text " + PHONE_DISPLAY + ", or text the word CREDIT to " + KEYWORD_DISPLAY + " and we reach out fast.",
    },
    {
      keys: ["who", "founder", "jelinsky", "alteus", "owner", "about", "story", "mentor", "degree", "started", "history", "background"],
      reply:
        "Grand Ascension was started by Jelinsky Alteus. He graduated with a Finance degree, struggled to pick his path, got a mentor, read, and learned credit inside and out, especially the laws that govern it. That understanding became this business. The full story is on the About page:",
      link: "https://ari-builds.github.io/grand-ascension/about.html",
      linkLabel: "Read Our Story",
    },
{
      keys: ["guarantee", "guaranteed", "results", "score go", "how fast", "improve", "worth", "legit", "scam", "real", "trust", "ripoff"],
      reply:
        "We do not promise a particular score increase, and results depend on how the bureaus respond. Here is the billing term: you pay nothing upfront. You get the free review and written plan first. Payment is due after the dispute work is complete. If your score starts below 600 and our work does not get it to at least 600, you do not pay for the package. You also get personal dispute letters and a process run item by item.",
    },
    {
      keys: ["cancel", "cancellation", "change my mind", "back out", "refund", "money back"],
      reply:
        "You can cancel within 3 days of signing your package, before any dispute letters are sent to the bureaus. On the last day of that window we reach out to confirm what you decide. If you cancel, send a written notice with your name and the name of the package you chose. Because payment happens after your disputes are finalized, there are no refunds or money-back guarantees needed beyond that window.",
    },
    {
      keys: ["serve", "area", "location", "where do you", "massachusetts", "remote", "online", "only in"],
      reply:
        "Grand Ascension is based in Massachusetts and works with clients across the state, fully remote and online. Report reviews, disputes, and updates all happen over text, phone, and email, so there is no need to meet in person.",
    },
    {
      keys: ["funding", "loan", "lender", "mortgage", "finance assistance", "capital", "business loan"],
      reply:
        "Grand Ascension also offers funding assistance and financial consulting. Clean up your report first, then we can talk about the path to financing. That work starts with the free consultation.",
      link: BOOK,
      linkLabel: "Book Free Consultation",
    },
    {
      keys: ["law", "legal", "fcra", "regulation", "govern", "bureau", "credit bureau", "fair credit"],
      reply:
        "Disputes run under the credit reporting rules that protect consumers, which is why a written dispute process matters. Jelinsky studied the laws that govern credit closely, and your plan is built around them. For legal advice beyond that, you would want a licensed attorney.",
    },
    {
      keys: ["blog", "articles", "posts", "coming soon", "read"],
      reply: "The blog is coming soon. We are writing on credit education, the dispute process, and building a stronger credit profile. Check back, or start with a free consult in the meantime:",
      link: BOOK,
      linkLabel: "Book Free Consultation",
    },
    {
      keys: ["slogan", "motto", "tagline"],
      reply: "Better Credit. Brighter Future.",
    },
    {
      keys: ["hi", "hello", "hey", "sup", "help", "start", "what can you", "options", "menu"],
      reply:
        "I am the Grand Ascension assistant. I can answer questions about pricing, disputes, the process, our story, or run a quick 30-second check to see if we can help. Pick a topic or type your question.",
      chips: TOPICS,
    },
  ];

  /* Full package breakdowns. These run before the generic FAQ so asking about
     a specific package always gets the complete details, who it's for, and a
     direct handoff to the CREDIT text thread. */
  var PACKAGES = [
    {
      keys: ["starter", "credit analysis", "analysis package", "$200", "200 dollar"],
      reply:
        "The Starter Plan (Credit Analysis Package):\n\n- Full credit report review\n- Written credit improvement plan\n- Personal credit score analysis\n\nWho it's for: you want to understand your report and hold a written plan before any disputing. It is the right starting point when you are not sure what is on your report yet.\n\nIf your report already has negative marks you want cleaned up, the Fresh Start Package is the natural step up.\n\nNo upfront payment. The free review and the written plan come first. Payment is due after the dispute work is complete. If your score starts below 600 and our work does not get it to at least 600, you do not pay at all.\n\nText the word CREDIT to 617-639-7975 and a consultant texts you right there to see how they can help:",
    },
    {
      keys: ["fresh start", "dispute package", "$450", "450 dollar", "hard inquiry", "hard inquiries", "inquiry"],
      reply:
        "Fresh Start Package is the Dispute Package and the most popular choice:\n\n- Everything in the Starter plan\n- Remove up to 10 hard inquiry items\n- Challenge up to 5 negative accounts\n- Dispute letters for negative entries\n- Personalized dispute strategy\n\nWho it's for: your report has real marks on it, like hard inquiries and late payments, and you are ready to act. Most people pick this one because it pairs the analysis with the removal work.\n\nIf marks are spread across the whole report and you want everything managed end to end, the Complete Premium Package is the full program.\n\nNo upfront payment. The free review and the written plan come first. Payment is due after the dispute work is complete. If your score starts below 600 and our work does not get it to at least 600, you do not pay at all.\n\nText the word CREDIT to 617-639-7975 and a consultant texts you right there to see how they can help:",
    },
    {
keys: ["complete repair", "repair package", "complete premium", "premium package", "$750", "750 dollar", "everything in fresh", "full program"],
      reply:
        "The Complete Premium Package is the full program:\n\n- Everything in the Fresh Start plan\n- Priority, expedited handling so your disputes move faster\n- Debt validation letters\n- Full ongoing dispute management\n- Financial roadmap toward rebuilding\n\nWho it's for: marks spread across your whole report (late payments, collections, repossessions, closed accounts), a history of setbacks, or you want the process handled end to end plus the path to financing.\n\nNo upfront payment. The free review and the written plan come first. Payment is due after the dispute work is complete. If your score starts below 600 and our work does not get it to at least 600, you do not pay at all.\n\nText the word CREDIT to 617-639-7975 and a consultant texts you right there to see how they can help:",
    },
  ];

  var SENSITIVE = /social security|ssn|card number|credit card number|debit|account number|routing|pin|password|passcode|bank login/;

  var SCREENER_STEPS = [
    { ask: "What's your first name?", field: "name" },
    { ask: "What's your phone number?", field: "phone" },
    {
      ask: "What's on your report? Pick any that apply.",
      field: "report",
      chips: ["Late payments", "Collections", "Reposessions", "Closed accounts", "Hard inquiries", "Not sure"],
    },
  ];

  function el(html) {
    var t = document.createElement("template");
    t.innerHTML = html.trim();
    return t.content.firstChild;
  }

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  var body, screen;

  function build() {
    var shell = el(
      '<div>' +
        '<button id="gaChatOpen" aria-label="Chat with Grand Ascension">' +
        '<span class="dot"></span><span>Ask us anything</span></button>' +
        '<div id="gaChat" role="dialog" aria-label="Grand Ascension chat">' +
        '  <div class="ga-head">' +
        '    <div class="ga-id"><span class="av">GA</span>' +
        '      <span class="ga-who"><b>Grand Ascension</b><span>Credit consultant, replies fast</span></span>' +
        "    </div>" +
        '    <button class="ga-close" aria-label="Close chat">&times;</button>' +
        "  </div>" +
        '  <div class="ga-body"></div>' +
        '  <div class="ga-in"><input type="text" placeholder="Type a question..." aria-label="Message"><button aria-label="Send">&#10148;</button></div>' +
        "</div>" +
        "</div>"
    );
    document.body.appendChild(shell);
    var openBtn = document.getElementById("gaChatOpen");
    var chat = document.getElementById("gaChat");
    body = chat.querySelector(".ga-body");
    var input = chat.querySelector("input");

    openBtn.addEventListener("click", function () {
      if (chat.classList.contains("open")) {
        close();
        return;
      }
      chat.classList.add("open");
      document.body.classList.add("ga-chat-open");
      if (!body.dataset.started) {
        body.dataset.started = "1";
        botMsg(
          "Hi, I'm the Grand Ascension assistant. Ask me about packages, disputes, the process, or our story, and I'll give you a straight answer.",
          function () {
            if (body.dataset.engaged) return;
            chips(TOPICS, handle);
          }
        );
      }
      input.focus();
    });
    chat.querySelector(".ga-close").addEventListener("click", close);

    var submit = function () {
      var v = input.value.trim();
      if (!v) return;
      userMsg(v);
      input.value = "";
      route(v);
    };
    chat.querySelector(".ga-in button").addEventListener("click", submit);
    input.addEventListener("keydown", function (e) {
      if (e.key === "Enter") submit();
    });
  }

  function close() {
    document.getElementById("gaChat").classList.remove("open");
    document.body.classList.remove("ga-chat-open");
  }

  function botMsg(text, then) {
    typing(function () {
      var b = el('<div class="ga-bubble ga-bot"></div>');
      b.innerHTML = esc(text);
      body.appendChild(b);
      body.scrollTop = body.scrollHeight;
      if (then) then();
    });
  }

  function botAction(text, actions) {
    typing(function () {
      var b = el('<div class="ga-bubble ga-bot"></div>');
      b.innerHTML = esc(text);
      body.appendChild(b);
      var act = el('<div class="ga-act"></div>');
      actions.forEach(function (a) {
        var btn = el('<a class="btn ' + (a.primary ? "btn-gold" : "btn-ghost") + '" target="_blank" rel="noopener"></a>');
        btn.textContent = a.label;
        btn.href = a.href;
        act.appendChild(btn);
      });
      body.appendChild(act);
      body.scrollTop = body.scrollHeight;
    });
  }

  function typing(then) {
    clearChips();
    var t = el('<div class="ga-bubble ga-bot ga-typing"><i></i><i></i><i></i></div>');
    body.appendChild(t);
    body.scrollTop = body.scrollHeight;
    setTimeout(function () {
      t.remove();
      then();
    }, 400 + Math.random() * 300);
  }

  function userMsg(text) {
    body.dataset.engaged = "1";
    body.appendChild(el('<div class="ga-bubble ga-user"></div>')).textContent = text;
  }

  function chips(list, onPick) {
    var c = el('<div class="ga-chips"></div>');
    list.forEach(function (label) {
      var b = el('<button class="ga-chip"></button>');
      b.textContent = label;
      b.addEventListener("click", function () {
        userMsg(label);
        onPick(label);
      });
      c.appendChild(b);
    });
    body.appendChild(c);
    body.scrollTop = body.scrollHeight;
  }

  function clearChips() {
    var cs = document.querySelectorAll(".ga-chips");
    for (var i = 0; i < cs.length; i++) cs[i].remove();
  }

  /* ------------------------------------------------------------------ */
  /*  Routing.  Professional, knows what it knows and what it does not.  */
  /* ------------------------------------------------------------------ */

  function route(text) {
    var n = text.toLowerCase();

    clearChips();

    if (screen && screen.step !== undefined && screen.step < SCREENER_STEPS.length) {
      screenStepInput(text);
      return;
    }

    /* Never take or repeat sensitive data. */
    if (SENSITIVE.test(n)) {
      botMsg(
        "Please don't share sensitive numbers here, and never email them either. No one at Grand Ascension will ask for your Social Security number, card numbers, or bank details in a chat. A real consultant will only request what is needed during a secure consultation."
      );
      botAction("Book the free consult and talk to a human who can guide you safely:", [
        { label: "Book Free Consultation", href: BOOK, primary: true },
        { label: "Text 'CREDIT'", href: KEYWORD_SMS },
      ]);
      return;
    }

    /* Package details first: a named package always wins over generic intent. */
    var ph = null;
    PACKAGES.forEach(function (p) {
      var hits = 0;
      p.keys.forEach(function (k) {
        if (n.indexOf(k) !== -1) hits++;
      });
      if (hits > 0 && (!ph || hits > ph.hits)) ph = { hits: hits, p: p };
    });

    if (ph) {
      botAction(ph.p.reply, [
        { label: "Text 'CREDIT' to 617-639-7975", href: KEYWORD_SMS, primary: true },
        { label: "Book Free Consultation", href: BOOK },
      ]);
      return;
    }

    /* Recommendation: no package named, but they want help choosing. */
    if (/which .*package|which .*plan|which one|recommend|what .*fit|what should|help me choose|pick|best for me/.test(n)) {
      botAction(
        "Quick way to think about it:\n\n- A couple of marks or you just want the plan? Starter.\n- Marks plus inquiries you want removed? Fresh Start Package.\n- Marks all over and you want it handled end to end? Complete Premium Package.\n\nJelinsky goes over exact pricing on your free consultation. Text the word CREDIT and a consultant texts you back right there to confirm which one fits you:",
        [
          { label: "Text 'CREDIT' to 617-639-7975", href: KEYWORD_SMS, primary: true },
          { label: "Book Free Consultation", href: BOOK },
        ]
      );
      return;
    }

    if (/book|schedule|appointment|reserve|calendar|sign me|qualify|check|help me|\bstart\b|free consult|screener/.test(n)) {
      startScreener();
      return;
    }

    /* The assistant can read your report? No. Be honest, then solve it. */
    if (/my score|my report|check my|what is my|pull my|my credit/.test(n)) {
      botMsg(
        "I can't pull your report, and I won't guess a score. That is exactly why the consultation is free. A consultant looks at your report and tells you what can be challenged, straight and honest."
      );
      botAction("Book a free 30-minute consult:", [
        { label: "Book Free Consultation", href: BOOK, primary: true },
      ]);
      return;
    }

    /* Scope: big personal finance calls are for a human. */
    if (/should i (buy|rent|lease|borrow|take)|loan approval|can i get (a|an)|advice on|is it a good (time|idea)/.test(n)) {
      botMsg(
        "I can answer questions about credit repair and the process, but a big financial decision deserves careful advice on your full picture. That is best done with your consultant in a session."
      );
      botAction("Book a free 30-minute consult:", [
        { label: "Book Free Consultation", href: BOOK, primary: true },
      ]);
      return;
    }

    /* Praise, thanks, small talk. */
    if (/thanks|thank you|thx|appreciate|ok|okay|great|awesome|cool|perfect|nice|good phone/.test(n)) {
      botMsg("Happy to help. Anything else about packages, disputes, the process, or our story?");
      return;
    }

    var hit = null;
    FAQ.forEach(function (f) {
      var hits = 0;
      f.keys.forEach(function (k) {
        if (n.indexOf(k) !== -1) hits++;
      });
      if (hits > 0 && (!hit || hits > hit.hits)) hit = { hits: hits, f: f };
    });

    if (hit) {
      if (hit.f.link) {
        botAction(hit.f.reply, [{ label: hit.f.linkLabel || "Open", href: hit.f.link, primary: true }]);
      } else {
        botMsg(hit.f.reply);
      }
      if (hit.f.chips) {
        chips(hit.f.chips, handle);
      } else if (/price|package|how much|cost|worth|legit|scam/.test(n)) {
        chips(["Starter plan", "Fresh Start Package", "Complete Premium Package"], handle);
      }
      return;
    }

    /* Full-AI mode: route free-form questions to the bot brain, keep the
       honest hand-off as the fallback. */
    askAi(text, localUnknown);
  }

  function localUnknown(text) {
    botMsg(
      "I don't have a solid answer for that one, and I won't make one up. The right move is a free 30-minute consult where you can ask it directly."
    );
    chips(["Book a consult", "Packages", "What can be disputed", "Our story"], handle);
  }

  /* Full-AI path. Sends the full conversation history to the bot's /site-chat endpoint.
     Expected payload: {"site":"grandascension","messages":[{role,content}...]}
     Expected response: {"reply":"..."}
     Shows a typing indicator while waiting. Falls back to the local knowledge
     base only if the request fails. */
  function askAi(text, fallback) {
    if (!CHAT_ENDPOINT) { fallback(); return; }

    // Build conversation history from the chat bubbles
    var messages = [];
    var bubbles = body.querySelectorAll(".ga-bubble");
    bubbles.forEach(function (b) {
      var isUser = b.classList.contains("ga-user");
      var isBot = b.classList.contains("ga-bot") && !b.classList.contains("ga-typing");
      if (isUser || isBot) {
        var content = b.textContent.trim();
        if (content) {
          messages.push({ role: isUser ? "user" : "assistant", content: content });
        }
      }
    });

    // Ensure the current message is in the history
    var lastUser = messages.length && messages[messages.length - 1].role === "user" && messages[messages.length - 1].content === text;
    if (!lastUser) {
      messages.push({ role: "user", content: text });
    }

    // Show typing indicator while the request is in flight
    clearChips();
    var t = el('<div class="ga-bubble ga-bot ga-typing"><i></i><i></i><i></i></div>');
    body.appendChild(t);
    body.scrollTop = body.scrollHeight;

    var done = false;
    var finish = function (fn) {
      if (done) return;
      done = true;
      t.remove();
      fn();
    };

    try {
      fetch(CHAT_ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-GA-Origin": "chat-widget" },
        body: JSON.stringify({ site: "grandascension", messages: messages }),
      })
        .then(function (r) { if (!r.ok) throw new Error("bad status"); return r.json(); })
        .then(function (d) {
          var reply = String(d.reply || "").trim();
          finish(function () {
            botMsg(reply || "No answer right now. A real consultant can help.");
          });
        })
        .catch(function () { finish(fallback); });
    } catch (e) { finish(fallback); }
  }

  function handle(text) {
    route(text);
  }

  /* ------------------------------------------------------------------ */
  /*  Screener.  NLP-lite: collects name, phone, report items.           */
  /* ------------------------------------------------------------------ */

  function startScreener() {
    screen = { data: {}, step: 0, report: [] };
    botMsg("Great, let's do a quick check. Three questions, about 30 seconds.", askStep);
  }

  function askStep() {
    if (screen.step >= SCREENER_STEPS.length) {
      finishScreen();
      return;
    }
    var s = SCREENER_STEPS[screen.step];
    botMsg(s.ask, function () {
      if (s.chips) {
        chips(s.chips.concat(["Something else / not sure"]), handleReportChip);
      }
    });
  }

  function handleReportChip(word) {
    if (screen.report.indexOf(word) === -1 && word !== "Something else / not sure" && word !== "Not sure") {
      screen.report.push(word);
      chips(["Add more", "That's everything"], handleReportDone);
      return;
    }
    screen.step++;
    askStep();
  }

  function handleReportDone(word) {
    screen.step++;
    askStep();
  }

  function screenStepInput(text) {
    var s = SCREENER_STEPS[screen.step];
    if (s.field === "name") {
      screen.data.name = text;
    } else if (s.field === "phone") {
      screen.data.phone = text;
    } else if (s.field === "report" && text && text !== "Something else / not sure" && text !== "Not sure") {
      if (screen.report.indexOf(text) === -1) screen.report.push(text);
      chips(["Add more", "That's everything"], handleReportDone);
      return;
    }
    screen.step++;
    askStep();
  }

  function finishScreen() {
    botAction(
      "You're all set, " + esc(screen.data.name || "friend") + ". Here's the move:\n\n" +
        "Book a free 30-minute consultation and we'll review your report together.",
      [
        { label: "Book Free Consultation", href: BOOK, primary: true },
        { label: "Text 'CREDIT'", href: KEYWORD_SMS },
      ]
    );
    botMsg("Or text the word CREDIT to " + KEYWORD_DISPLAY + " and we reach out to you.", function () {
      chips(["Book it", "Close"], handleFinish);
    });
  }

  function handleFinish(word) {
    if (word === "Book it") {
      botAction("Perfect. Pick a time that works for you:", [
        { label: "Book Free Consultation", href: BOOK, primary: true },
      ]);
    } else {
      close();
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", build);
  } else {
    build();
  }
})();
