=====================================
UX and UI design: planning a website
=====================================

.. admonition:: Learning intentions

   * Explain the difference between UX and UI
   * Write design criteria for a website
   * Draw a site map and wireframes
   * Compare and evaluate different design ideas

.. container:: lesson-paths

   .. admonition:: Core path
      :class: path-core

      Everyone does these. They are the minimum you need for the assessment.

      #. Read `UX and UI`_ and `Design criteria`_.
      #. Do `Activity: evaluate a real website`_ and `Activity: suggest two improvements`_.
      #. Draw a `Site map`_ and one wireframe for your portfolio (`Wireframes`_).
      #. Start your `Style guide`_.
      #. Do the `Check your understanding`_ quiz.

   .. admonition:: Extension path
      :class: path-extension

      Finished the core? Try these to stretch yourself.

      * Draw **two** different home page wireframes, and compare them (`Generating and comparing ideas`_).

----

UX and UI
---------

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * -
     - **UX: user experience**
     - **UI: user interface**
   * - Question
     - Is it **easy and pleasant to use**?
     - What does it **look like**?
   * - Includes
     - How people find things, how many clicks it takes, whether it makes sense
     - Colours, fonts, buttons, icons, spacing
   * - Like a car...
     - Is it comfortable and easy to drive?
     - What colour is it? What do the controls look like?

A website can look beautiful (good UI) but be confusing to use (bad UX). You need
both.

Good UX habits
~~~~~~~~~~~~~~

* **Consistent navigation**: the menu is in the same place on every page.
* **Clear labels**: "Contact" is better than "Reach out to the vibe".
* **Show where you are**: highlight the current page in the menu.
* **Three clicks**: important things should be easy to reach.
* **Fast**: small images, simple pages.
* **Readable**: short paragraphs, headings, good contrast.

----

Design criteria
---------------

**Design criteria** are the tests you will use to judge whether your website is
successful. Write them **before** you build, so you can check against them at the
end. Good criteria are specific and can be tested.

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Too vague
     - Specific and testable
   * - The site looks good
     - The site uses no more than 3 colours and 2 fonts, all listed in a style guide
   * - It's easy to use
     - A new user can reach any page from the home page in 2 clicks or fewer
   * - It works on phones
     - All pages display without sideways scrolling at 375 px wide
   * - It's accessible
     - All images have alt text and all text passes a 4.5 : 1 contrast check

----

Site map
--------

A **site map** shows every page and how they link.

.. figure:: images/site_map.svg
   :width: 80%
   :alt: A site map with Home at the top linking to About, Animation, Design and Contact pages

   A simple site map for a portfolio.

----

Wireframes
----------

A **wireframe** is a simple sketch of a page layout. It uses boxes and labels,
not colours or real pictures. It lets you plan **where things go** before you
write any code.

.. figure:: images/wireframe.svg
   :width: 100%
   :alt: Two wireframes of the same home page. Desktop shows header with nav, a large hero image box, three cards in a row and a footer. Mobile shows the same parts stacked in one column.

   Desktop and mobile wireframes of the same page.

Wireframe rules
~~~~~~~~~~~~~~~

* Draw a box with a cross through it for an **image**.
* Draw wavy or straight lines for **paragraphs**.
* Write the real headings and menu labels.
* Draw both a **desktop** and a **mobile** version.
* Add notes: colours, fonts, what happens when something is clicked.

You can draw wireframes on paper, or use a free tool such as **Figma**,
**Canva** or **Whimsical** if your school allows it.

----

Style guide
-----------

A **style guide** lists the colours, fonts and styles a website uses, so every
page looks like it belongs to the same site. It is part of your design folio for
:doc:`web_11_portfolio_assessment`. When you build the site, the style guide
turns straight into CSS (see **Colour variables** in :doc:`web_05_css_basics`).

Here is an example for a portfolio site.

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Part
     - Choice
     - Notes
   * - Text colour
     - Navy ``#1d3557``
     - 11.56 : 1 on the background. Passes.
   * - Background
     - Off-white ``#f1faee``
     - Softer than pure white
   * - Button
     - White text on red ``#c1121f``
     - 6.22 : 1. Passes. Rounded corners (30 px).
   * - Links
     - Blue ``#457b9d``, underlined
     - 4.59 : 1 on white. Passes. Use on white boxes only.
   * - Headings font
     - Poppins, bold
     - A friendly sans serif from Google Fonts
   * - Body font
     - Open Sans, 18 px
     - Easy to read on a phone
   * - Images
     - Rounded corners (8 px)
     - Every image has alt text
   * - Spacing
     - 16 px between items, 32 px between sections
     - Same on every page

.. admonition:: Activity: start your style guide

   For your portfolio, choose and write down:

   #. **Three to five colours**, each with its job (text, background, button,
      links) and its hex code. Check each text colour against its background
      with the contrast checker in :doc:`web_08_responsive_accessibility`.
   #. **Two fonts**: one for headings and one for body text, with a size.
   #. **A button style**: colours, corners and what happens on hover.
   #. **One rule each** for images and spacing.

----

Generating and comparing ideas
------------------------------

Do not stop at your first idea. Draw **two or three different** home page
layouts, then compare them against your design criteria.

.. list-table::
   :header-rows: 1
   :widths: 40 20 20 20

   * - Design criterion
     - Idea A
     - Idea B
     - Idea C
   * - Work is visible on the home page without scrolling
     - ✓
     - ✗
     - ✓
   * - Menu is easy to find
     - ✓
     - ✓
     - ✗
   * - Layout will work on a phone
     - ✓
     - ✓
     - ✓
   * - **Total**
     - 3
     - 2
     - 2

Then explain your choice: "I chose Idea A because it meets all three criteria and
shows my best GIF straight away."

----

Activity: evaluate a real website
---------------------------------

Choose a website you use (a game, a shop, a sport club, your school). Answer:

#. Who is the audience? What do they want to do on the site?
#. **UX:** try to do one task (find the opening hours, the price, a contact
   email). How many clicks did it take? What was confusing?
#. **UI:** describe the colours, fonts and images. Do they suit the audience?
#. Test it on a phone (or the device toolbar). What changes?
#. Give **two** specific improvements.

----

Activity: suggest two improvements
----------------------------------

A client shows you their website and asks how to make it better. This is a very
common exam question. Good answers look at the site through five lenses.

.. list-table::
   :header-rows: 1
   :widths: 20 45 35

   * - Lens
     - Ask yourself
     - Example problem
   * - **Usability**
     - Can people do what they came for, quickly?
     - The booking link is hidden at the bottom of a long page.
   * - **Clarity**
     - Is it obvious what the site is and what to do next?
     - There is no clear heading, so visitors cannot tell what the business does.
   * - **Functionality**
     - Does everything work?
     - A menu link goes to a page that does not exist.
   * - **Aesthetics**
     - Does it look good and suit the audience?
     - Five different fonts and clashing colours look messy and untrustworthy.
   * - **Accessibility**
     - Can everyone use it, including people with low vision or a screen reader?
     - Pale grey text on white is hard to read, and images have no alt text.

**How to write each improvement** (a 2-mark answer has both parts):

#. **State** the problem and the change: *"The text is pale grey on white. Change
   it to dark navy."*
#. **Explain** how the change helps users: *"This raises the contrast above 4.5 : 1,
   so people with low vision, or anyone reading on a phone in the sun, can read
   it."*

**Your turn.** Press **Run** to see the music school's home page. Find at least
**four** problems, then write up your **two** best improvements using the
pattern above. If you like, fix them in the code too.

.. codeplayground:: Westside Music Lessons
   :editor-height: 300

   --- task ---
   Find four problems, one from each of at least three lenses. Write your two best
   improvements as "state" plus "explain". Then fix them in the code. The checks
   tick as you fix four of the problems.

   --- html ---
   <div class="top">westside music</div>
   <p class="intro">We have been teaching since 1998 and our teachers have
   lots of experience with all sorts of instruments and we teach all ages
   from five and up on weekdays and on Saturday mornings at our studio.</p>
   <img src="images/photo.svg" width="200">
   <p class="small">Guitar, piano, drums, singing</p>
   <a href="book.html">click here</a>

   --- css ---
   body { font-family: "Comic Sans MS", cursive; background: #ffff66; }
   .top { font-size: 15px; color: #ff00ff; font-family: Impact, sans-serif; }
   .intro { color: #bbbbbb; font-family: "Courier New", monospace; }
   .small { font-size: 11px; color: #ff9900; }
   a { color: #ffff00; }

   --- checks ---
   html: h1 | Clarity: the business name is a real <h1> heading
   html: img[alt]:not([alt=""]) | Accessibility: the image has alt text
   changed: a | Usability: the link says where it goes, not "click here"
   css: \.intro\s*\{[^}]*color\s*:(?!\s*#bbb) | Accessibility: the intro text is no longer pale grey

   --- solution-html ---
   <header>
     <h1>Westside Music Lessons</h1>
     <a class="book" href="book.html">Book a trial lesson</a>
   </header>
   <p>Lessons for ages 5 and up, on weekdays and Saturday mornings.</p>
   <img src="images/photo.svg" width="200" alt="Our studio">
   <ul>
     <li>Guitar</li>
     <li>Piano</li>
     <li>Drums</li>
     <li>Singing</li>
   </ul>

   --- solution-css ---
   body { font-family: Arial, sans-serif; background: #fffdf5; color: #1f2937; }
   h1 { font-family: Georgia, serif; color: #6b21a8; }
   .intro { color: #1f2937; }
   .book {
     display: inline-block;
     background: #6b21a8;
     color: #ffffff;
     padding: 10px 18px;
     border-radius: 6px;
     text-decoration: none;
     font-weight: bold;
   }

.. dropdown:: Problems a strong answer would find

   * **Clarity:** the business name is a small plain ``div``, not an ``<h1>``
     heading, so it does not stand out and search engines do not see it as the
     page title.
   * **Accessibility:** the grey and orange text and the yellow link have very
     low contrast on the yellow background (the link is almost invisible). The
     image has no alt text.
   * **Usability:** "click here" does not say where the link goes. A clear call
     to action such as **Book a trial lesson**, styled as a button near the top,
     would get more bookings.
   * **Aesthetics:** four different fonts, and colours that clash, make the site
     look unprofessional. One heading font, one body font and a small colour
     palette would look more trustworthy.
   * **Clarity:** the long intro sentence is hard to read. Short sentences, or a
     list of the instruments and class times, would be quicker to scan.

   Model improvement: *"The link text 'click here' does not tell users where it
   goes. I would change it to a large 'Book a trial lesson' button at the top of
   the page, so parents can see straight away how to book, which should increase
   bookings."*


----

Check your understanding
------------------------

.. classifying::
   :delimiter: =>
   :bins: UX, UI
   :instructions: Is each item mostly about UX (how it works) or UI (how it looks)?

   The number of clicks to reach the shop => UX
   Whether users can find the contact page => UX
   The menu is in the same place on every page => UX
   The page loads quickly on mobile data => UX
   The colour of the buttons => UI
   The font used for headings => UI
   The style of the icons => UI
   Rounded corners on the cards => UI

.. mcqgroup::
   :show-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      What is a **wireframe**?

      [x] A simple sketch of where things go on a page, using boxes and labels | Yes.
      [ ] The finished website | No.
      [ ] A list of all the pages | That is a site map.
      [ ] The CSS file | No.

   .. multichoice::

      Which is the best design criterion?

      [ ] The website is cool | Not testable.
      [ ] People will like it | Not specific.
      [x] Every page can be reached from the home page in 2 clicks or fewer | Yes. Specific and testable.
      [ ] It uses nice colours | Not testable.

   .. multichoice::

      What does UX stand for?

      [x] User experience | Yes.
      [ ] User extra | No.
      [ ] Universal exchange | No.
      [ ] Unique explanation | No.

   .. multichoice::

      Why draw a mobile wireframe as well as a desktop one?

      [x] The layout often needs to change to fit a small screen | Yes.
      [ ] Phones cannot show websites | They can.
      [ ] Teachers like more drawings | The real reason is responsive design.
      [ ] Mobile sites have different content | Usually the same content, different layout.

   .. multichoice::

      Why write design criteria **before** you build?

      [x] So you can test your finished site against clear goals | Yes.
      [ ] Because it is required by law | No.
      [ ] So you do not need to test | You still test.
      [ ] So the site loads faster | No.
