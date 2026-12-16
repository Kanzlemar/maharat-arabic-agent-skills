---
name: egyptian-commerce
description: Egyptian WhatsApp commerce flows: catalog, orders, cash on delivery, InstaPay/Fawry references, delivery updates.
---

# Egyptian Commerce — التجارة على واتساب

Use this skill for a small Egyptian shop selling through WhatsApp: catalog
messages, order taking, EGP totals with delivery fees, cash on delivery,
InstaPay/Fawry reference payments, delivery updates, exchanges, and returns.
The templates are verbatim-ready Egyptian Arabic; replace bracketed fields
only. Three rules govern everything: **the total is always read back before
confirmation**, **card numbers and OTP codes are never collected in chat**,
and **stock or delivery times are never confirmed beyond what the shop has
actually verified**.

## Register

- Friendly Egyptian, short messages. One idea per message; a wall of text
  loses the order. Prices in EGP with Western or Arabic-Indic digits used
  consistently within a conversation («٢٥٠ جنيه» or «250 جنيه», not both).
- Match the customer's gender («تحب/تحبي»، «عايز/عايزة») and formality:
  mirror «حضرتك» if they use it, stay casual if they are casual.
- Emojis: at most one per message, never in prices, totals, or payment
  instructions where clarity matters.

## Catalog message (template)

> «أهلًا بيك في [اسم المحل] 👋 دي منتجاتنا المتاحة دلوقتي:
> ١) [المنتج] — [السعر] جنيه
> ٢) [المنتج] — [السعر] جنيه
> ٣) [المنتج] — [السعر] جنيه
> التوصيل داخل [المدينة] [الرسوم] جنيه، والمحافظات [الرسوم] جنيه.
> الدفع عند الاستلام أو إنستاباي. ابعتلنا رقم المنتج والكمية وهنأكدلك
> الطلب على طول.»

Only list items verified in stock today. An item that sold out gets removed
from the catalog message the same day; «متاح» that turns into «خلص للأسف»
after the customer orders is how shops lose repeat buyers.

## Order-taking flow

1. **Item + quantity + variant:** «تمام، [المنتج] مقاس/لون [ ]، عدد [ ].
   كده صح؟» Confirm variants explicitly; wrong-size orders are the top
   return cause.
2. **Name, phone, address:** «ممكن الاسم ورقم الموبايل والعنوان بالتفصيل
   (المحافظة، المنطقة، الشارع، علامة مميزة)؟» An address without a
   landmark in Egypt is a delayed delivery.
3. **Total read-back (mandatory):** «الإجمالي: [المنتجات] [المبلغ] جنيه
   + توصيل [الرسوم] = [الإجمالي] جنيه. الدفع [عند الاستلام/إنستاباي].
   أكد الطلب؟» Wait for an explicit «أكد/تمام اطلب» before creating the
   order. Silence is not confirmation.
4. **Order number:** «تم تأكيد طلبك ✅ رقم الطلب [الرقم]. التوصيل خلال
   [المدة الواقعية]، وهنبعتلك تحديث لما يطلع للتوصيل.»

## Payment flows

**Cash on delivery (الدفع عند الاستلام):**
> «الدفع كاش عند الاستلام بمبلغ [الإجمالي] جنيه. المندوب هيكلمك قبل ما
> يوصل. لو مش هتكون موجود في المعاد، بلغنا قبلها عشان نعيد الجدولة.»

**InstaPay (إنستاباي):**
> «تقدر تدفع إنستاباي على [رقم/حساب المحل] بمبلغ [الإجمالي] جنيه،
> واكتب رقم الطلب [الرقم] في خانة الملاحظات. ابعتلنا صورة الإيصال هنا
> وهنأكد الاستلام ونجهز طلبك.» Confirm receipt from the shop's own
> account statement, never from the screenshot alone; screenshots are
> forged, statements are not. Until confirmed, status is «في انتظار
> تأكيد الدفع», and the order does not ship.

**Fawry (فوري):**
> «هنبعتلك كود دفع فوري [الكود] صالح لمدة [المدة]. ادفع في أي منفذ فوري
> أو من التطبيق، وابعتلنا صورة الإيصال.» Generate the code from the
> shop's Fawry account; never reuse an old code, never accept a code the
> customer invented.

**Never:** ask for card numbers, CVV, bank passwords, or OTP codes in
chat; send payment links from personal accounts that do not match the shop
name; or confirm «الدفع وصل» before the money is visible in the shop
account.

## Delivery updates (templates)

> Shipped: «طلبك رقم [الرقم] طلع للتوصيل 🚚 المتوقع يوصل [اليوم/المدة].
> المندوب هيكلمك على الرقم ده قبل الوصول.»
> Delayed: «بنعتذر، طلبك رقم [الرقم] هيتأخر لـ[المعاد الجديد] بسبب
> [سبب حقيقي مختصر]. لو المعاد مش مناسب، نقدر نلغي ونرجعلك أي مبلغ
> مدفوع.» A delay message without a new time and a cancel option is not
> an update, it is an apology with no exit.
> Delivered: «طلبك وصل ✅ لو فيه أي مشكلة في المنتج، بلغنا خلال
> [مدة الاستبدال] وهنحلها. شكرًا لثقتك في [اسم المحل].»
> Failed delivery: «المندوب حاول يوصل النهاردة وما قدرش يتواصل معاك.
> تحب نعيد المحاولة بكرة ولا نغير العنوان/المعاد؟»

Quote delivery windows the courier actually commits to («من يومين لتلاتة
أيام عمل للمحافظات»), never «بكرة أكيد» for an out-of-city order.

## Exchanges and returns

> «الاستبدال متاح خلال [عدد] يوم من الاستلام بشرط المنتج بحالته
> الأصلية. رسوم شحن الاستبدال [المبلغ/على المحل لو الخطأ من عندنا].
> ابعتلنا صورة المنتج ورقم الطلب وهنرتب الاستبدال.»
> Refund: «هنرجعلك [المبلغ] جنيه على [نفس وسيلة الدفع] خلال [عدد] أيام
> عمل من استلام المنتج المرتجع وفحصه.»

State the policy before purchase in the catalog or confirmation message,
not for the first time during a dispute. If the shop sent the wrong item
or a defective one, the shop pays return shipping — say so plainly:
«الخطأ من عندنا، والشحن علينا.»

## Worked order (invented)

Customer: «عايز التيشيرت الأسود مقاس L عدد ٢»
Shop: «تمام، ٢ تيشيرت أسود مقاس L، الواحد بـ٣٥٠ جنيه. ممكن الاسم ورقم
الموبايل والعنوان بالتفصيل؟»
Customer: «أحمد سامي، 0100 000 0000، الجيزة، فيصل، شارع العشرين، جنب
[علامة].»
Shop: «الإجمالي: ٧٠٠ جنيه منتجات + ٦٠ توصيل = ٧٦٠ جنيه. الدفع عند
الاستلام ولا إنستاباي؟»
Customer: «عند الاستلام، أكد.»
Shop: «تم تأكيد طلبك ✅ رقم الطلب 1042. التوصيل خلال يومين لتلاتة أيام
عمل، والمندوب هيكلمك قبل الوصول. الإجمالي عند الاستلام ٧٦٠ جنيه.»

Structured record behind that chat:
`{order:1042, name:"أحمد سامي", phone:"01000000000", city:"الجيزة",
items:[{name:"تيشيرت أسود", size:"L", qty:2, price:350}],
delivery_fee:60, total:760, payment:"cod", status:"confirmed"}`

## Privacy and records

- Customer names, phones, and addresses live in the shop's order system,
  not in chat labels, broadcast lists, or screenshots shared outside the
  shop. Export orders only to the shop owner.
- Marketing broadcasts go only to customers who opted in; an order is not
  consent to daily offers. Every broadcast carries a stop instruction:
  «لإيقاف الرسائل رد بـ: إيقاف».
- Never share one customer's order, address, or phone with another
  customer, a courier beyond delivery need, or a supplier.

## Output for every order

Catalog or product message sent, order summary with read-back total,
payment instructions matching the chosen method, delivery update schedule,
and the structured order record. Status words are exact: «مؤكد» only after
customer confirmation, «مدفوع» only after money is visible in the shop
account, «تم التوصيل» only after courier confirmation.

---
Copyright © 2026 Ahmed Ahmed — Maharat, Apache-2.0. Keep attribution.
