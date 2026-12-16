---
name: whatsapp-arabic
description: Design Arabic WhatsApp customer flows in Egyptian dialect with clear menus, escalation, and privacy-safe data collection. Use when building WhatsApp bots, booking, support, or commerce flows for Arabic users.
---

# WhatsApp Arabic — تدفقات واتساب بالعامية المصرية

Use this skill to design, write, and review WhatsApp Business flows for
Egyptian and Arabic-speaking customers: booking, support, orders, reminders,
and payment instructions. The output is copy the customer actually reads, in
dialect they actually speak — not translated formal Arabic.

## First principles

- Write Egyptian dialect for Egyptian customers, not Modern Standard Arabic.
  «عايز تحجز إمتى؟» converts; «يرجى تحديد موعد الحجز» gets ignored.
- One question per message. WhatsApp is a chat, not a form. Never send a
  five-field form in one bubble.
- Every message must be answerable by tapping or by a short reply. If the
  customer has to type a paragraph, the flow is wrong.
- Numbers, dates, and prices are read back before any commitment.
- A human escape hatch («اكتب: موظف») appears in every menu, always.

## The 24-hour window and opt-in (hard platform rules)

- Inside 24 hours of the customer's last message you may send free-form text.
- Outside that window you may only send a pre-approved template message.
  Design every re-engagement as a template, never as free text.
- Marketing templates need explicit opt-in. Collect it in-flow:
  «تحب نبعتلك العروض الجديدة على واتساب؟ رد بـ: أيوه / لأ»
  Store the answer with a timestamp; honour «لأ» and «إلغاء» immediately.
- Utility templates (order update, appointment reminder, payment receipt)
  still need the customer to have started the conversation or consented.
- Never buy number lists. A blocked number kills the whole channel.

## Menu design

- Maximum 3 reply buttons, or a list of maximum 10 rows. More than that and
  customers stop reading.
- Button labels: verb + object, under 20 characters.
  Good: «احجز موعد»، «تابع طلبك»، «كلّم موظف».
  Bad: «الخدمات المتاحة لدينا»، «اضغط هنا للمزيد من المعلومات».
- Numbered text menus still work for older customers:
  ```
  أهلاً بيك في عيادة النور 👋
  اختار رقم:
  1️⃣ احجز موعد
  2️⃣ غيّر موعدك
  3️⃣ اسأل عن الأسعار
  4️⃣ كلّم موظف
  ```
- Accept the number, the word, and common misspellings («حجز»، «احجز»، «1»).
  Never reply «اختيار غير صحيح» without re-showing the menu.

## Message templates (copy-ready Egyptian dialect)

### Greeting / first contact
```
أهلاً بيك يا {الاسم} 👋
أنا مساعد {اسم النشاط}. أقدر أساعدك في الحجز والاستفسار ومتابعة طلبك.
تحب تبدأ بإيه؟
```

### Booking flow, step by step
```
تمام، نحجزلك. تحب مع أي دكتور؟
1️⃣ د. سارة — باطنة
2️⃣ د. كريم — أطفال
```
```
يوم إيه يناسبك؟ عندنا فاضي:
السبت 14/12 — 5:00 و 6:30 مساءً
الأحد 15/12 — 4:00 مساءً
```
```
تمام، حجزتلك مع د. سارة يوم السبت 14/12 الساعة 5:00 مساءً.
الكشف 300 جنيه. لو عايز تغيّر أو تلغي رد بـ: تغيير
```

### Reminder (utility template, outside 24h window)
```
تذكير: موعدك بكرة السبت 14/12 الساعة 5:00 مساءً مع د. سارة.
لو مش هتقدر تيجي، رد بـ: إلغاء — عشان ندي الميعاد لحد تاني.
```

### Order confirmation with cash on delivery
```
طلبك اتأكد ✅
2 × قميص أبيض مقاس L = 900 جنيه
التوصيل: 60 جنيه
الإجمالي عند الاستلام: 960 جنيه
العنوان: {العنوان}
هيوصلك خلال يومين. للمتابعة رد بـ: طلبي
```

### Payment instructions (never collect card numbers in chat)
```
تقدر تدفع بـ InstaPay على الرقم ده: 0100XXXXXXX
أو كاش عند الاستلام.
بعد التحويل ابعتلنا صورة الإيصال هنا وهنأكدلك على طول.
```

### Price inquiry with honest limits
```
سعر الكشف 300 جنيه، والاستشارة خلال أسبوعين مجاناً.
التحاليل والأشعة ليها أسعار لوحدها حسب الحالة،
الدكتور بيحددها بعد الكشف. تحب تحجز؟
```

### Apology / delay
```
آسفين على التأخير يا {الاسم} 🙏
طلبك اتأخر يوم بسبب ضغط الشحن، وهيوصلك بكرة بالكتير.
لو عايز تلغي وتسترد فلوسك رد بـ: إلغاء
```

## Collecting data without scaring people

- Ask name → phone → address, one per message, each with a reason:
  «رقم موبايلك عشان المندوب يكلمك قبل ما يوصل».
- Egyptian mobile format: 11 digits starting 010/011/012/015. Accept
  Arabic-Indic digits (٠١٠…) and convert silently; never scold the format.
- Never ask for national ID, card numbers, OTP codes, or passwords in chat.
  If a flow needs them, move to a secure page and say why.
- Confirm the full summary before saving; let the customer fix one field
  without restarting the whole flow.

## Escalation scripts

Trigger escalation on: anger words, repeated failure (2+ misunderstood
replies), medical/legal/financial questions, or the customer typing «موظف».
```
حقك علينا، هحوّلك لموظف يكمل معاك بنفسه.
مواعيدنا من 10 صباحاً لـ 10 مساءً، وهيرد عليك خلال ساعة بالكتير.
رقم طلبك: {رقم} — خليه معاك.
```
Hand the human a summary: who, what they wanted, what the bot already
collected, and where it got stuck. Never make the customer repeat themselves.

## Tone rules

- «حضرتك» for older customers and clinics; «إنت/إنتي» only if the brand
  voice is young and the customer used it first. When unsure, حضرتك.
- Emojis: maximum one per message, functional not decorative (✅ تأكيد،
  📍 عنوان، ⏰ تذكير). No emoji in payment or complaint messages.
- No religious greetings assumptions, no gender guessing from names.
- Short sentences. If a message needs scrolling, split it.

## Quality checks before shipping a flow

1. Read every message aloud — if it sounds like a government form, rewrite.
2. Test with Arabic-Indic digits, misspellings, and voice-note replies.
3. Simulate the 24h window expiring mid-flow: does the template resume it?
4. Check every price/date is read back and every promise is verifiable.
5. Confirm opt-out («إلغاء» / «وقف») works from any state.

## Output shape

Deliver: flow map (states and transitions), exact message copy per state,
button/list labels, template messages flagged for approval, escalation
triggers, and the data fields collected with their reasons.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.
