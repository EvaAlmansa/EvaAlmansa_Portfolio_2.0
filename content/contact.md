---
title: "Contact"
cover: "/images/beginning_selvaggioblue.jpg"
---

<p>Feel free to ask me anything about my work. I am delighted to expand my network of contacts.</p>
<form id="contact-form" accept-charset="UTF-8" action="https://formspree.io/f/mjvdqlye" class="black-80 sans-serif" method="POST" role="form">
<label class="f6 b db mb1 mt3 sans-serif mid-gray" for="name">Your Name</label>
<input aria-labelledby="name" class="w-100 f5 pv3 ph3 bg-light-gray bn" id="name" name="name" placeholder=" " required="" type="text"/>
<label class="f6 b db mb1 mt3 sans-serif mid-gray" for="email">Email Address</label>
<input aria-labelledby="email" class="w-100 f5 pv3 ph3 bg-light-gray bn" id="email" name="email" placeholder=" " required="" type="email"/>
<div class="requirements f6 gray glow i ph3 overflow-hidden">
      An email address is required.
    </div>
<label class="f6 b db mb1 mt3 sans-serif mid-gray" for="message">Message</label>
<textarea aria-labelledby="message" class="w-100 f5 pv3 ph3 bg-light-gray bn h4" id="message" name="message"></textarea>
<input class="db w-100 mv2 white pa3 bn hover-shadow hover-bg-black bg-animate bg-black" type="submit" value="Send"/>
</form>

<div id="form-status" role="status" aria-live="polite" class="f5 mv3 mid-gray"></div>

<script>
document.getElementById('contact-form').addEventListener('submit', async function (e) {
  e.preventDefault();
  var form = e.target, status = document.getElementById('form-status'), btn = form.querySelector('[type=submit]');
  var label = btn.value; btn.disabled = true; btn.value = 'Sending…'; status.textContent = '';
  try {
    var r = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } });
    if (r.ok) { status.textContent = 'Thank you! Your message has been sent.'; form.reset(); }
    else {
      var d = await r.json().catch(function () { return {}; });
      status.textContent = (d.errors && d.errors.map(function (x) { return x.message; }).join(', ')) || 'Sorry, something went wrong. Please try again.';
    }
  } catch (err) { status.textContent = 'Network error. Please try again.'; }
  btn.disabled = false; btn.value = label;
});
</script>

<hr/>

## Network

I reserve this space for all those people whom I would like to promote, whom I admire for their magnificent vocation.

---

- Marta Almansa   
  (Excellent) Digital Artist   
  Speaks: Spanish / English / German   
  Portfolio & Contact: <https://drawingprozac.carrd.co/>

![](/images/marta_illustrations.png)
