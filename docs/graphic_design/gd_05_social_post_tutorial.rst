=====================================
Tutorial: design a social media post
=====================================

.. admonition:: Learning intentions

   * Set up a Photoshop document at the right size for social media
   * Use shapes, text, layer styles and clipping masks
   * Line things up with guides and the align tools
   * Follow a client's brand guide

.. dropdown:: Key words for this lesson
   :icon: book

   * :term:`Brand guide`: rules for a brand's logo, colours and fonts
   * :term:`Clipping mask`: shows a layer only inside the shape of the layer below
   * :term:`Layer`: a see-through sheet that holds one part of an image
   * :term:`Alignment`: lining things up along an edge or centre line
   * :term:`Call to action`: words that tell the audience what to do next
   * :term:`Hierarchy`: showing the most important thing first
   * :term:`Feedback`: comments from others, used to improve your work

.. container:: lesson-paths

   .. admonition:: Core path
      :class: path-core

      Everyone does these. They are the minimum you need for the assessment.

      #. Do `Sketch three ideas first`_, then `Plan the layout first`_ in the layout lab.
      #. Follow Steps 1 to 10 and export the post.
      #. Go through `Make it better: checklist`_ and fix anything that fails.
      #. Do `Activity: test your post`_ with two people.
      #. Do the `Check your understanding`_ quiz.

   .. admonition:: Extension path
      :class: path-extension

      Finished the core? Try these to stretch yourself.

      * Do the `Extension challenges`_: a Story version, a matching "one week to go" post, or an animated heading.

----

Common social media sizes
-------------------------

Social media sites change their sizes from time to time, so check the platform's
help pages before a real job. These sizes are widely used:

.. list-table::
   :header-rows: 1
   :widths: 35 30 35

   * - Format
     - Size (pixels)
     - Shape
   * - Square feed post
     - 1080 × 1080
     - 1 : 1
   * - Portrait feed post
     - 1080 × 1350
     - 4 : 5
   * - Story / Reel / TikTok
     - 1080 × 1920
     - 9 : 16 (tall)
   * - Video thumbnail
     - 1280 × 720
     - 16 : 9 (wide)

.. admonition:: Safe zones

   On Stories and Reels the app puts buttons and captions over the top and bottom
   of your design. Keep important text and logos away from the top 250 and bottom
   340 pixels or so. The student kit has guide templates that show these areas.

----

The client
----------

**Riverbend Community Garden** is holding a **Spring Planting Day**. They want a
square post to invite local families.

.. admonition:: You need

   From the **graphic design student kit**, the ``riverbend_brand`` folder:

   * ``riverbend_logo.png``
   * ``riverbend_brand_guide.pdf`` (colours, fonts and rules)
   * ``garden_scene.png`` (an illustration you can use in the post)

Read the brand guide first. It says:

.. list-table::
   :widths: 30 70

   * - Main colours
     - Leaf green ``#2E7D32``, Sunflower yellow ``#F9C80E``, Soil brown ``#5D4037``
   * - Background colour
     - Cream ``#FFF8E7``
   * - Fonts
     - Headings: a bold rounded sans serif (such as **Nunito Black** or **Arial Rounded**). Body: a plain sans serif.
   * - Logo rules
     - Do not stretch, recolour or rotate the logo. Leave space around it.

----

Sketch three ideas first
------------------------

Designers sketch several ideas before they open Photoshop. **Thumbnail
sketches** are small, rough and quick: two or three minutes each. Nobody marks
the drawing. The point is to try different layouts fast.

#. Draw three boxes about the size of a phone screen.
#. In each box, sketch a **different** layout for the Riverbend post. Move the
   picture, the heading and the details to new places each time.
#. Number the hierarchy in each sketch: **1** for the first thing you see, **2**
   for the next, then **3**.
#. Circle your best idea. Write one sentence that says why, using a design
   word.

.. tip::

   Make the ideas really different. "Picture at the top" and "picture filling
   the background with the heading over it" are two ideas. The same layout in a
   new colour is not.

----

Plan the layout first
---------------------

Designers often plan a layout quickly before they build it properly. Another
student started this Riverbend post but did not read the brand guide. Fix their
draft here first, then build your own version in Photoshop in the steps below.

.. layoutlab:: Plan the Riverbend post
   :id: gd05-riverbend
   :format: square
   :formats: square, portrait, story
   :background: #FFF8E7
   :palette: #2E7D32 Leaf green, #F9C80E Sunflower yellow, #5D4037 Soil brown, #FFF8E7 Cream, #FFFFFF White
   :fonts: rounded, sans
   :checks: hierarchy, alignment, contrast, safezone, readable, overlap, brand

   --- task ---
   1. **Square post:** fix every problem in the feedback. The heading must use a brand colour and a brand font.
   2. Line up the heading, details and button with **Centre on post**. In Photoshop this is **Align horizontal centres**.
   3. Keep the logo inside the 60 px margin (turn on **Margins**).
   4. Click **Portrait**, then **Story**. Each one starts as a copy of your design. Move things until every check is green again.
   5. On the Story, turn on **App buttons** to see what the app covers. Keep text and the logo out of the red safe zones.

   Download your PNGs if you want to show your teacher your plan.

   --- elements ---
   picture | x=340 y=80 w=400 h=400 shape=circle
   text | SPRING PLANTING DAY | x=540 y=470 size=80 weight=bold font=script color=#e53935 align=centre role=heading
   text | Saturday 12 October, 10 am to 2 pm\nBring the family: free seedlings for kids! | x=540 y=620 size=36 font=sans color=#5D4037 align=centre
   rect | x=330 y=800 w=420 h=110 color=#F9C80E radius=40
   text | All welcome | x=550 y=826 size=44 weight=bold font=rounded color=#FFFFFF align=centre
   logo | Riverbend | x=980 y=960 w=120 color=#2E7D32 role=logo

   --- example ---
   picture | x=340 y=90 w=400 h=400 shape=circle
   text | SPRING PLANTING DAY | x=540 y=525 size=76 weight=bold font=rounded color=#2E7D32 align=centre role=heading
   text | Saturday 12 October, 10 am to 2 pm\nBring the family: free seedlings for kids! | x=540 y=640 size=36 font=sans color=#5D4037 align=centre
   rect | x=330 y=790 w=420 h=110 color=#F9C80E radius=40
   text | All welcome | x=540 y=819 size=44 weight=bold font=rounded color=#5D4037 align=centre
   logo | Riverbend | x=900 y=900 w=120 color=#2E7D32 role=logo

----

Step 1: New document
--------------------

#. **File > New**.
#. Width **1080**, Height **1080**, **Pixels**. Resolution **72**.
   Colour Mode **RGB Color**. Background **White**. Click **Create**.
#. Save straight away as ``riverbend_post_yourname.psd``.

Step 2: Guides
--------------

Guides are lines that help you line things up. They do not print or export.

#. **View > Guides > New Guide Layout...**
#. Tick **Columns** (Number 3) and **Rows** (Number 3). Tick **Margin** and set all
   four to ``60 px``. Click **OK**.
#. You now have a rule of thirds grid and a 60 px margin. Keep text inside the
   margin.

.. tip::

   Show or hide guides with **Ctrl + ;** (semicolon).

Step 3: Background colour
-------------------------

#. Click the **Foreground colour** square at the bottom of the toolbar. Type the
   hex code ``FFF8E7`` and click **OK**.
#. Select the Background layer and press **Alt + Backspace** to fill it with the
   foreground colour.

Step 4: Add the illustration in a shape (clipping mask)
-------------------------------------------------------

A **clipping mask** lets a picture show only inside a shape.

#. Choose the **Ellipse tool** (**U**; hold the Rectangle tool to find it).
#. Hold **Shift** and drag a large circle in the top two thirds of the canvas. The
   fill colour does not matter.
#. Drag ``garden_scene.png`` onto the canvas and press **Enter**. Make sure its
   layer is **directly above** the circle layer.
#. Right-click the picture layer and choose **Create Clipping Mask**. The picture
   now only shows inside the circle.
#. Use the **Move tool** to move the picture around inside the circle until it
   looks good.

Step 5: Add the heading
-----------------------

#. Choose the **Type tool** (**T**). Click below the circle and type
   ``SPRING PLANTING DAY``.
#. In the **Character** panel set the font to the brand heading font, size about
   ``90 pt``, colour leaf green ``#2E7D32``.
#. Press **Ctrl + Enter** to finish.

Step 6: Add the details
-----------------------

#. Make a **new** text box (click somewhere else with the Type tool) and type:

   .. code-block:: text
      :class: no-copybutton

      Saturday 12 October, 10 am to 2 pm
      Bring the family: free seedlings for kids!

#. Use the body font, about ``36 pt``, colour soil brown ``#5D4037``.
#. Make the date **bold** so it stands out (hierarchy).

Step 7: Add a "button" shape
----------------------------

#. Choose the **Rectangle tool**. In the Properties panel, set the corner radius to
   about ``40 px``.
#. Draw a rectangle under the details. Set the fill to sunflower yellow ``#F9C80E``.
#. Type ``All welcome`` on top of it in soil brown.
#. Add a gentle shadow: double-click the rectangle layer (not the name) to open
   **Layer Style**. Tick **Drop Shadow**, set Opacity to about ``25%``, Distance
   ``6``, Size ``10``.

Step 8: Add the logo
--------------------

#. Drag ``riverbend_logo.png`` onto the canvas. Hold **Shift** while you resize so
   it does not stretch. Press **Enter**.
#. Place it in a corner inside the margin.

Step 9: Line everything up
--------------------------

#. In the Layers panel, **Ctrl**-click the heading, details and button layers.
#. Choose the **Move tool**. In the options bar, click **Align horizontal centres**.
#. Check that nothing touches the 60 px margin.

Step 10: Export
---------------

#. Save the PSD (**Ctrl + S**).
#. **File > Export > Export As...**
#. Format **PNG** (or **JPG** at quality 80 or above). Check the size is 1080 × 1080.
#. Click **Export** and name it ``riverbend_post_yourname.png``.

----

Make it better: checklist
-------------------------

.. list-table::
   :header-rows: 1
   :widths: 75 25

   * - Check
     - Done?
   * - Can you read the heading from across the room (or at phone size)?
     - ☐
   * - Is the most important information the most obvious? (hierarchy)
     - ☐
   * - Do all the colours come from the brand guide?
     - ☐
   * - Is the logo the right shape, not stretched?
     - ☐
   * - Is there enough white space? Does it feel crowded?
     - ☐
   * - Are things lined up?
     - ☐

Get feedback
------------

After a while your eyes get used to your own design, so you stop seeing its
problems. Someone from the audience will spot what you miss.

Ask **open** questions that do not give away the answer.

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Ask this
     - Not this
   * - What is this post about?
     - Do you like it?
   * - What did you look at first?
     - Is the heading big enough? (This tells them what to look for.)
   * - What should you do after seeing it?
     - Is it good?
   * - What would you change?
     - It's fine, isn't it?

Write down what each person says, then decide what to change.

.. list-table::
   :header-rows: 1
   :widths: 20 45 35

   * - Who
     - What they said
     - What I will change
   * - Mia (Year 9)
     - "I didn't see the date at first."
     - Make the date bigger and bold.
   * - Josh (Year 10)
     - "It's about a garden day. I'd go."
     - Nothing: the message is clear.

Activity: test your post
~~~~~~~~~~~~~~~~~~~~~~~~

#. Show your exported post on a phone to **two people**. Do not explain it
   first.
#. Ask the four questions in the "Ask this" column and record their answers in
   a table.
#. Make at least **one** improvement.
#. Write one sentence about it, for example: "Two people did not notice the
   date, so I made it bigger and bold, and now it is the second thing people
   see."

----

Extension challenges
--------------------

* Make a **Story** version (1080 × 1920) using the same design. Keep text out of
  the safe zones.
* Make a **"one week to go"** post that uses **repetition** so it clearly belongs
  to the same set.
* Turn your post into a short animated GIF: make the heading fade in using what you
  learned in :doc:`/animation/anim_05_tweening_banner`.

----

Check your understanding
------------------------

.. ordering:: text
   :no-indent:

   Read the client's brand guide
   Create a new 1080 x 1080 RGB document
   Add guides and a margin
   Fill the background with the brand colour
   Add pictures, shapes and text
   Align everything and check the hierarchy
   Export as PNG or JPG

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      What size is a standard square feed post?

      [x] 1080 × 1080 pixels | Yes.
      [ ] 1080 × 1920 pixels | That is a Story or Reel.
      [ ] 1280 × 720 pixels | That is a video thumbnail.
      [ ] 300 × 300 pixels | Too small for a clear post.

   .. multichoice::

      What does a **clipping mask** do?

      [x] Shows a picture only inside the shape of the layer below it | Yes.
      [ ] Cuts the canvas to a smaller size | That is the Crop tool.
      [ ] Deletes a layer | No.
      [ ] Adds a shadow | That is a layer style.

   .. multichoice::

      Why should you hold **Shift** when resizing a logo?

      [x] To keep its proportions so it does not stretch | Yes.
      [ ] To make it bigger faster | No.
      [ ] To change its colour | No.
      [ ] To make a copy | No.

   .. multichoice::

      What is a **brand guide**?

      [ ] A list of social media sites | No.
      [x] A document from the client with rules about their colours, fonts and logo | Yes.
      [ ] A Photoshop tutorial | No.
      [ ] A type of font | No.

   .. multichoice::

      Why keep important text out of the **safe zones** on a Story?

      [x] App buttons and captions can cover those areas | Yes.
      [ ] The text will print in the wrong colour | Stories are not printed.
      [ ] Photoshop will not let you type there | It will.
      [ ] It makes the file smaller | No.
