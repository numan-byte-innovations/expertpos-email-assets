# Expert POS New Year Emails: পাঠানোর guide

## ফোল্ডারে কী আছে
- `emails/`: ৬টা email এর final HTML। Image গুলো jsDelivr CDN থেকে আসবে, unsubscribe link এ Brevo র tag বসানো আছে। Design এ কোনো পরিবর্তন করা হয়নি।
- `github-upload/images/`: এই ছবিগুলো GitHub এ upload করতে হবে।
- `set_cdn_url.py`: repo বা username অন্য হলে এটা দিয়ে link আবার বসানো যাবে।

## ধাপ ১: ছবিগুলো CDN এ তুলুন (GitHub + jsDelivr, একদম free)
1. GitHub এ **public** repo খুলুন, নাম দিন `expertpos-email-assets`। Account: `numan-byte-innovations` (অন্য account হলে নিচে ধাপ ১ক দেখুন)।
2. Repo তে **Add file → Upload files** এ যান। `github-upload` এর ভেতরের পুরো `images` ফোল্ডারটা টেনে এনে ছেড়ে দিন, তারপর **Commit**।
3. Browser এ এই link খুলে দেখুন ছবি আসছে কিনা:
   https://cdn.jsdelivr.net/gh/numan-byte-innovations/expertpos-email-assets@main/images/ecommerce-hero.jpg
   ছবি দেখা গেলে CDN তৈরি।

**ধাপ ১ক (username বা repo র নাম আলাদা হলে):**
```
python3 set_cdn_url.py "<পুরোনো txt ফোল্ডার>" emails "https://cdn.jsdelivr.net/gh/<username>/<repo>@main/images"
```

> খেয়াল রাখবেন: ছবিগুলো পাঠানো email এর ভেতর থেকে link হয়ে আছে। তাই পরে কখনো repo মুছবেন না বা ছবির নাম বদলাবেন না।

## ধাপ ২: পাঠানো (Brevo free plan, সবচেয়ে ভালো উপায়)
Free plan এ দিনে ৩০০টা email পাঠানো যায়।
1. brevo.com এ free account খুলুন, তারপর আপনার sender email verify করুন।
2. Contacts এ গিয়ে customer list import করুন (CSV)। প্রতিটা segment (Ecommerce, Restaurant…) এর জন্য আলাদা list বানালে ভালো।
3. Campaigns → Create email campaign → editor হিসেবে **HTML / Code your own** বেছে নিন।
4. `emails/` থেকে সংশ্লিষ্ট `.html` file টা text editor এ খুলুন, **পুরো code copy করে paste করুন**।
5. আগে নিজের Gmail এ **test email** পাঠিয়ে phone আর desktop দুটোতেই দেখে নিন, তারপর সঠিক list এ পাঠান।

## Gmail এ সরাসরি paste করলে কেন হবে না
Gmail এর compose box এ HTML code paste করা যায় না। আর browser এ খুলে Ctrl+A / Ctrl+C করে paste করলে সাধারণত hero র background ছবি আর mobile এর style গুলো হারিয়ে যায়। ফলে design ভেঙে যায়।
