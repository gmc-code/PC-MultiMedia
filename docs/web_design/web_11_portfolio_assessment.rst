=================================
Assessment: website portfolio
=================================

.. admonition:: Task summary

   **Type:** Portfolio

   **You will:** design, build, test and evaluate a multi-page website: either a
   portfolio of the work you made in Multimedia this semester (Option A), or a
   website for a client (Option B).

   **Hand in:** design folio (design brief for Option B, criteria, site map,
   wireframes, style guide), the
   zipped website folder, a testing table and an evaluation.

.. container:: lesson-paths

   .. admonition:: Core path
      :class: path-core

      Do all of these to pass.

      #. Meet every item in `Requirements`_.
      #. Hand in testable design criteria, a site map, wireframes and a style guide (and, for Option B, the `Design brief document (Option B)`_).
      #. Use one external stylesheet with flexbox and a working media query, and add one JavaScript feature that works.
      #. Test your site at 375 px and with a classmate, and record the results in your testing table.
      #. Answer every question in `Evaluation questions`_, and tick every box in the `Hand-in checklist`_.

   .. admonition:: Extension path
      :class: path-extension

      These lift your work towards the top of the rubric.

      * Compare two design ideas, and give clear reasons for your choice.
      * Write clean, commented code that passes the W3C validator.
      * Add two or more JavaScript features, each in its own function.
      * Judge your site against every criterion, with evidence from testing.

----

The brief
---------

Your teacher will tell you which option your class is doing.

.. tab-set::
   :class: bordered-tabs

   .. tab-item:: Option A: your portfolio

      **Client:** you, as a young multimedia designer.

      **Purpose:** a portfolio website that you could show to a future employer,
      course or client. It presents your animation and graphic design work and
      tells visitors who you are.

      **Audience:** teachers, employers and people looking for a designer.

   .. tab-item:: Option B: a client website

      Choose **one** client. Each wants a website that advertises what they
      offer and gets visitors to take action.

      **Northside Bike Kitchen** is a community workshop where people learn to
      fix their own bikes. It runs repair nights, sells second-hand bikes and
      needs volunteers. It wants a friendly site with the workshop times, a
      bikes-for-sale page and a short how-to video. Most visitors are students and
      young adults on their phones.

      **Tidewater Kayak Tours** runs guided sunrise and sunset paddles for
      beginners and families. It wants a site that shows the tours and prices,
      answers safety questions and makes booking easy. It also wants photos and a
      map that make people want to go.

      **Little Notes Music School** teaches piano, guitar and singing to children
      aged 5 to 12. Parents are the main visitors. They want to see the teachers,
      the class times and the fees, and to feel the school is safe and fun. The
      school also wants a page of free practice tips.

      Or describe your own local business or club (check it with your teacher).

Design brief document (Option B)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Before you design anything, write a one or two page **design brief** that shows
you understand the client. Use these headings:

#. **The client:** who they are and what they offer, in your own words.
#. **Target audience:** who will use the site (for example parents, students,
   tourists or businesses), with their age, needs and devices.
#. **Purpose and user activities:** what the site must achieve, and what users
   should be able to *do* on it, such as "book a tour" or "find the class times".
#. **Features:** the content and features the client asked for (video, map,
   price list, gallery, contact form) and one extra feature you suggest.
#. **Colour scheme:** your palette with hex codes, and **why** it suits the client
   and audience (see :doc:`/graphic_design/gd_02_colour`).
#. **Layout sketch:** a labelled sketch of the home page that names the semantic
   elements (``header``, ``nav``, ``main``, ``section``, ``footer``) and shows
   where the logo, menu, images and text go.

A strong brief is specific. "The audience is everyone" earns little credit;
"parents aged 30 to 45 who check the site on their phone after work" earns a lot.

Requirements
~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Area
     - Must have
   * - **Pages**
     - **Option A:** at least 4 pages: **Home** (``index.html``), **About**,
       **Animation**, **Graphic design**. Optional: Contact, Web, Blog.
       **Option B:** at least 3 pages that suit the client, such as **Home**,
       **Services** (or **Tours**, **Classes**) and **Contact**.
   * - **HTML**
     - Correct page structure on every page; semantic elements (``header``,
       ``nav``, ``main``, ``footer``); headings in order; at least one list and
       one table or form
   * - **Navigation**
     - The same menu on every page. All links work.
   * - **Media**
     - **Option A:** your GIFs and social media posts, each with alt text and a
       caption. **Option B:** relevant, good-quality images and at least one
       animated GIF. **Both:** at least one video or audio file, or embed, and
       links to other pages or sites where they help the user.
   * - **CSS**
     - One external stylesheet linked to every page; a consistent colour scheme
       and font pairing; box model spacing; flexbox layout
   * - **Responsive**
     - At least one media query; works at 375 px without sideways scrolling
   * - **JavaScript**
     - At least one interactive feature (dark mode, gallery, show/hide, greeting)
   * - **Accessibility**
     - Passes the accessibility checklist in :doc:`web_08_responsive_accessibility`
   * - **Legal**
     - A credits section for any images, fonts or code you did not create

.. tip::

   The ``portfolio_template`` folder in the starter kit gives you four linked
   pages with a basic header, nav and footer. You may start from it, but you must
   change the design to make it your own.

----

Stage 1: Investigate and define
-------------------------------

#. Look at **three** websites like the one you are making (designer portfolios
   for Option A, or similar businesses for Option B). For each, note one UX
   strength, one UI strength and one weakness.
#. **Option B:** write your `Design brief document (Option B)`_.
#. Write at least **five design criteria**. Each one must be specific and
   testable (see :doc:`web_09_ux_design`). Include at least one for each of:
   usability, appearance, responsiveness and accessibility.

Stage 2: Design
---------------

#. **Site map** showing all pages and links.
#. **Two different** home page wireframes. Compare them against your criteria and
   choose one, with reasons.
#. **Wireframes** for the other pages (desktop and mobile for at least the home
   page).
#. **Style guide**: your colour palette (hex codes and contrast ratios), fonts,
   heading sizes, and an example button and card.

Stage 3: Build
--------------

* Build in this order: HTML structure for all pages → navigation → CSS → images
  and media → responsive → JavaScript.
* Keep your files organised:

  .. code-block:: text
     :class: no-copybutton

     portfolio_yourname/
     ├── index.html
     ├── about.html
     ├── animation.html
     ├── design.html
     ├── css/
     │   └── style.css
     ├── js/
     │   └── script.js
     └── images/

* Comment your CSS and JavaScript so someone else could understand it.
* Save versions: zip your folder at the end of each lesson
  (``portfolio_v3.zip``).

Stage 4: Test
-------------

Use ``testing_table.pdf`` from the kit, or copy this table.

.. list-table::
   :header-rows: 1
   :widths: 30 30 20 20

   * - Test
     - Expected result
     - Actual result
     - Fixed?
   * - Click every menu link on every page
     - Goes to the right page
     -
     -
   * - Every image loads and has alt text
     - No broken images
     -
     -
   * - View at 375 px wide
     - No sideways scroll; menu is usable
     -
     -
   * - HTML validator (validator.w3.org)
     - No errors
     -
     -
   * - Tab through the page with the keyboard
     - Can reach every link and button
     -
     -
   * - Dark mode (or your JS feature)
     - Works and can be switched back
     -
     -
   * - Contrast checker on text colours
     - At least 4.5 : 1
     -
     -

Ask **two** classmates to use your site and complete a task (for example "Find
Sam's bouncing ball GIF"). Record how long it took and any problems.

Stage 5: Evaluate
-----------------

Answer the evaluation questions below.

----

Rubric
------

.. list-table::
   :header-rows: 1
   :widths: 16 21 21 21 21

   * - Criterion
     - Beginning
     - Developing
     - Proficient
     - Advanced
   * - **Design** (design brief, criteria, site map, wireframes, style guide)
     - Little planning
     - Some wireframes; brief or criteria are vague
     - Brief matches the client's needs; testable criteria; complete site map, wireframes and style guide; two ideas compared
     - Thorough, professional design folio; ideas critically compared with clear reasons
   * - **HTML and structure**
     - Several pages broken or missing
     - All pages exist; some structure errors
     - Valid, semantic HTML; working navigation; media with alt text
     - Clean, well-commented, validated code across all pages
   * - **CSS and responsive design**
     - Little styling
     - Consistent styling; layout breaks on phones
     - External CSS, flexbox layout, working media query, consistent design
     - Polished, original design that works well at all sizes
   * - **JavaScript**
     - No working interactivity
     - One feature, partly working
     - One feature fully working with a reusable function
     - Two or more features; clear, modular, commented code
   * - **Testing and evaluation**
     - Little testing
     - Some tests recorded
     - Full testing table; user feedback; problems fixed
     - Evaluation judges the site against every criterion with evidence and realistic improvements

.. tip::

   **See what each level looks like:** :doc:`web_11_examples` has a Developing,
   a Proficient and an Advanced home page, with notes on why each earns its
   level.

----

Evaluation questions
--------------------

.. structuredquestion:: Website evaluation
   :total-marks: 15

   .. subquestion:: Evaluate your website against each of your design criteria. For each, say whether it was met and give evidence.
      :marks: 5

      .. model-answer::

         Lists each criterion with a clear judgement (met, partly met, not met)
         and specific evidence from testing, for example "Met: in user testing both
         classmates found the GIF in under 10 seconds."

   .. subquestion:: Explain why content, structure and presentation are kept separate in your website. Give an example from your code.
      :marks: 3

      .. model-answer::

         Explains that HTML holds content and structure and CSS holds presentation,
         so the look can be changed in one file and the content can be read by
         screen readers and search engines. Gives an example, such as changing the
         brand colour once in style.css to update every page.

   .. subquestion:: Describe one bug you found while building or testing and how you fixed it.
      :marks: 3

      .. model-answer::

         Describes the symptom, how it was found (validator, console, testing),
         the cause and the fix, for example a broken image caused by a capital
         letter in the file name.

   .. subquestion:: Describe two improvements you would make in the future, and explain how each would benefit users.
      :marks: 4

      .. model-answer::

         Two specific, realistic improvements (such as compressing images to WebP
         or adding captions to the video) each linked to a clear user benefit
         (faster loading on mobile data; accessibility for deaf users).

----

Hand-in checklist
-----------------

Tick each item as you finish it. Your ticks are saved in this browser.

.. checklist:: Website portfolio: before you hand in
   :id: web-portfolio-handin
   :done: Everything is ticked. Zip your folder and hand it in.

   ## Hand in
   Design brief document (Option B only)
   Design criteria (at least five, testable)
   Site map and wireframes (two home page ideas compared)
   Style guide with hex codes and contrast ratios
   Website folder, zipped, with ``index.html`` at the top level
   Completed testing table and user feedback
   Credits for images, fonts and code
   Evaluation answers
   ## Quality check
   Every page has ``<!DOCTYPE html>``, ``lang``, ``<title>`` and the viewport tag
   The HTML validator shows no errors on any page
   The same menu is on every page, and every link works
   If I started from the template, I changed at least six things (colours, fonts, layout, images, header, footer)
   File and folder names are lowercase with no spaces
   Every image has alt text, and no image is bigger than it needs to be
   The site works at 375 px wide with no sideways scrolling
   I can reach every link and button with the **Tab** key
   My JavaScript feature works, and the console shows no red errors
   I unzipped my zip file on another computer and the site still works
