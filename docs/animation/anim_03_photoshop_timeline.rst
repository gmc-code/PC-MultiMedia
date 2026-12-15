=====================================
Photoshop basics: layers and frames
=====================================

.. admonition:: Learning intentions

   * Find your way around the Photoshop workspace
   * Use layers to keep parts of a picture separate
   * Use the Timeline panel to turn layers into animation frames
   * Make your first looping GIF: a face that blinks
   * Choose the right file type at each step, and manage your files

.. dropdown:: Key words for this lesson
   :icon: book

   * :term:`Layer`: a see-through sheet that holds one part of an image
   * :term:`Timeline`: the Photoshop panel that shows your frames in order
   * :term:`Frame`: one still picture in an animation
   * :term:`Delay`: how long a frame stays on screen
   * :term:`Loop`: an animation that plays again from the start
   * :term:`Animated GIF`: an image file whose frames play in a loop
   * :term:`File management`: naming, saving and organising files so you can find them

.. container:: lesson-paths

   .. admonition:: Core path
      :class: path-core

      Everyone does these. They are the minimum you need for the assessment.

      #. Follow `Tutorial: a blinking face`_ to the end and save the PSD and the GIF.
      #. Use `Try it: frames and delays`_ to see how frames and delays change the speed.
      #. Read `File types and file management`_ and set up your project folder.
      #. Do the `Check your understanding`_ quiz.

   .. admonition:: Extension path
      :class: path-extension

      Finished the core? Try these to stretch yourself.

      * Do the `Extension challenges`_: a half-closed blink, a double blink and a smile.
      * Use the `Useful frame tricks`_ to tidy your Timeline.

----

The Photoshop workspace
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Part
     - What it does
   * - **Menu bar** (top)
     - File, Edit, Image, Layer and more. Most commands live here.
   * - **Options bar** (under the menu)
     - Settings for the tool you have chosen, such as brush size.
   * - **Toolbar** (left)
     - Tools such as Move (**V**), Brush (**B**), Eraser (**E**), Type (**T**) and
       Rectangle Marquee (**M**).
   * - **Canvas** (middle)
     - Your picture.
   * - **Panels** (right)
     - Layers, Properties, Colour and more. Open any panel from the **Window** menu.
   * - **Timeline** (bottom)
     - Where you build animations. Open it with **Window > Timeline**.

.. tip::

   If your panels get messy, choose **Window > Workspace > Reset Essentials**.

   At the bottom of the toolbar are two colour squares. The top one is the
   **foreground** colour (what the brush and type use) and the one behind it is
   the **background** colour. Press **D** to reset them to black and white, and
   **X** to swap them.

----

Layers
------

Think of layers as clear plastic sheets stacked on top of each other. You can
draw on one sheet without changing the others.

* The layer at the **top** of the Layers panel is in **front**.
* Click the **eye** icon to hide or show a layer.
* Drag a layer up or down to change its order.
* Double-click a layer's name to rename it. **Always give layers clear names.**
* Click the **+** button (Create a new layer) at the bottom of the panel to add a layer.

.. admonition:: Why layers matter for animation

   In Photoshop, each animation frame remembers **which layers are visible**,
   **where they are**, and their **opacity**. So you animate by turning layers
   on and off, or by moving them, from frame to frame.

----

The Timeline panel
------------------

Photoshop has two kinds of timeline. For GIFs we use the **frame animation**
timeline.

#. Click **Window > Timeline**.
#. In the middle of the Timeline panel is a button with a small arrow next to it.
   Click the **arrow** and choose **Create Frame Animation**.
#. Click the **button**. You now have one frame.

.. figure:: images/timeline_panel.svg
   :width: 100%
   :alt: Diagram of the Photoshop frame animation timeline, labelling frames, frame delay, looping options, play controls, tween and new frame buttons

   The parts of the frame animation timeline.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Control
     - What it does
   * - **Frame thumbnails**
     - Each box is one frame. Click a frame to edit it.
   * - **Frame delay** (e.g. ``0 sec.`` under a frame)
     - Click it to choose how long the frame is shown.
   * - **Looping options** (e.g. ``Forever``)
     - How many times the GIF plays. Most GIFs loop **Forever**.
   * - **Play controls**
     - Go to first frame, back one frame, play, forward one frame.
   * - **Tween button**
     - Makes in-between frames for you (see :doc:`anim_05_tweening_banner`).
   * - **Duplicate frame** (+ icon)
     - Copies the selected frame.
   * - **Delete frame** (bin icon)
     - Deletes the selected frame.
   * - **Panel menu** (four lines, top right)
     - Extra commands, such as **Make Frames From Layers** and **Reverse Frames**.

----

Tutorial: a blinking face
-------------------------

In this tutorial you will make a face that blinks. The face uses two frames: eyes
open and eyes closed. By changing the delay on each frame, the blink looks
natural.

.. admonition:: You need

   From the **animation student kit**, the ``blink`` folder:
   ``face.png``, ``eyes_open.png`` and ``eyes_closed.png``.

Step 1: Load the parts as layers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Open Photoshop.
#. Click **File > Scripts > Load Files into Stack...**
#. Click **Browse**. Open the ``blink`` folder. Select all three PNG files and
   click **Open**, then **OK**.
#. Check the **Layers** panel. You should have three layers.
#. Drag the layers so ``face`` is at the **bottom** and the two eye layers are
   above it.

Step 2: Make frame 1 (eyes open)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Open the Timeline (**Window > Timeline**) and click **Create Frame Animation**.
#. In the Layers panel, turn **on** ``face`` and ``eyes_open``.
#. Turn **off** ``eyes_closed`` (click its eye icon).

Step 3: Make frame 2 (eyes closed)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. In the Timeline, click **Duplicate selected frame** (the + icon). You now have
   two frames. Frame 2 is selected.
#. In the Layers panel, turn **off** ``eyes_open`` and turn **on** ``eyes_closed``.
#. Click frame 1, then frame 2. The eyes should open and close.

Step 4: Set the timing
~~~~~~~~~~~~~~~~~~~~~~

People keep their eyes open for a few seconds, then blink very quickly.

#. Click the delay under **frame 1** and choose **2.0** seconds.
#. Click the delay under **frame 2** and choose **0.1** seconds.
#. Set the looping option to **Forever**.
#. Press the **Play** button (or the **space bar**). Does it look like a real
   blink?

Step 5: Save your work
~~~~~~~~~~~~~~~~~~~~~~

#. **File > Save As**. Choose **Photoshop (*.PSD)** and name it ``blink_yourname.psd``.
   The PSD keeps all your layers and frames so you can edit it later.
#. **File > Export > Save for Web (Legacy)...** (shortcut **Alt + Shift + Ctrl + S**).
#. Choose the **GIF** preset, check **Looping Options: Forever**, and click **Save**.
#. Name it ``blink_yourname.gif``.
#. Drag the GIF into a web browser to watch it play.

.. warning::

   A **GIF** cannot be edited like a PSD. It only keeps the finished frames.
   Always keep your **PSD** too.

Extension challenges
~~~~~~~~~~~~~~~~~~~~

* Add a third frame with the eyes **half closed** between open and closed. Does
  the blink look smoother?
* Make the face blink **twice** quickly, then wait. (Hint: you need more frames.)
* Draw your own mouth layers and make the face smile after it blinks.

Try it: frames and delays
~~~~~~~~~~~~~~~~~~~~~~~~~

Every frame in the Timeline has a **delay**: how long that frame stays on
screen. The frame lab uses the same delay choices as Photoshop. Try changing
the number of frames and the delay, and read the numbers under the controls.

.. framelab:: Frames and delays
   :motion: across
   :frames: 6
   :delay: 0.2
   :lock: motion, easing, squash

   1. Use 6 frames with a delay of 0.2 sec. How long does one play last?
   2. Keep the same length of time, but make it smoother: use 12 frames. What delay do you need now?
   3. Choose No delay (0 sec). Read the warning.
   4. Turn on Onion skin. It shows faded copies of the frames before, which is like lowering a layer's opacity to trace over it.
   5. Change Looping to Ping-pong. Why does the ball no longer jump back to the start?

.. admonition:: Answers
   :class: dropdown

   #. 6 × 0.2 sec = **1.2 seconds**.
   #. 12 × 0.1 sec = 1.2 seconds, so a delay of **0.1 sec**. Twice as many frames
      at half the delay takes the same time but looks smoother.
   #. Most browsers play a 0 sec delay at about 0.1 sec, so a GIF can look
      slower on a website than it did in Photoshop. Use 0.03 to 0.05 sec for fast
      movement.
   #. Onion skinning helps you keep your spacing even when you draw each frame.
   #. Ping-pong plays the frames forwards and then backwards, so the last frame
      leads back to the first. In Photoshop you do this by copying your frames
      and using **Reverse Frames** on the copies.

----

Useful frame tricks
-------------------

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Trick
     - How
   * - Make one frame per layer
     - Panel menu > **Make Frames From Layers**
   * - Frames are in the wrong order
     - Select all frames, then Panel menu > **Reverse Frames**
   * - Change the delay on many frames
     - Click the first frame, **Shift**-click the last frame, then change one
       delay. They all change.
   * - Change a layer in every frame at once
     - Select all frames first, then change the layer.
   * - A new layer keeps appearing in every frame
     - Panel menu > untick **New Layers Visible in All Frames**
   * - Trace over the last frame
     - Lower the old layer's **Opacity** to about 30% so you can see it under
       your new drawing. Set it back to 100% when you are finished.

----

File types and file management
------------------------------

Making an animation uses several file types, each at a different step.

.. list-table::
   :header-rows: 1
   :widths: 12 40 48

   * - Type
     - What it is
     - When you use it while making an animation
   * - **PSD**
     - Photoshop's own file. Keeps every layer, frame and setting.
     - Your **working file**. Save it often, so you can go back and edit any
       frame.
   * - **PNG**
     - A picture with lossless compression and an optional see-through
       background.
     - **Parts** you bring in, such as a character with no background, or a
       single frame exported for your storyboard or folio.
   * - **JPG**
     - A photo with lossy compression (small file, no transparency).
     - **Photo backgrounds** and reference pictures. Not for parts that need a
       see-through background.
   * - **GIF**
     - A picture that can hold many frames and loop, with up to 256 colours.
     - The **finished animation** you export to share on a website or social
       media.

File management
~~~~~~~~~~~~~~~

**File management** means saving, naming and organising your files so you (and
others) can always find the right one.

* **One folder per project**, with subfolders such as ``planning``, ``parts``,
  ``working`` and ``final``.
* **Clear names**: ``ball_bounce_v3.psd`` tells you what it is and which version.
  ``Untitled-1.psd`` tells you nothing.
* **Versions**: save a new numbered version before a big change, so a mistake
  cannot wreck all your work.
* **Back up** to the school cloud drive at the end of every lesson.

Why it matters: you lose less work, you can hand in the right file on time, you
can show your drafts as evidence of your process, and anyone working with you
can find things.

Compressing and zipping files
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Compression** makes a file smaller. A smaller file uploads, downloads and
loads on a web page faster, uses less storage and fits under email and upload
limits.

* **Image compression** happens when you export. JPG uses **lossy** compression:
  it throws away detail you are unlikely to notice. PNG and GIF use **lossless**
  compression: nothing is lost, but the files can be bigger.
* A **zip** file (``.zip``) squashes one or more files, or a whole folder, into a
  single smaller file. Nothing is lost, and unzipping gives back the originals.
  Zipping is the easiest way to hand in a project that has many files, such as a
  website. On Windows, right-click the folder and choose **Compress to ZIP file**
  (or **Send to > Compressed (zipped) folder**).

Activity: compare file types
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Make a comparison table of **four** image file types from this list: JPG, PNG,
GIF, SVG, TIFF, PSD. For each one, give:

* its pros and cons
* what it is suitable for
* whether web browsers can show it
* whether it is **raster** or **vector**
* whether it uses **lossy** or **lossless** compression

Then define these words in your own words: raster, vector, lossy, lossless. See
:doc:`/graphic_design/gd_04_images_copyright` for help.

----

Extra tutorial: animated sketch effect
--------------------------------------

This GIF makes a photo look like it is being drawn by hand, with lines that
"boil" and wiggle. It is a great way to practise layers and frames.

#. Open a photo of an object with a **plain background**. If it is very large,
   resize it with **Image > Image Size**.
#. **Unlock** the photo layer (click the padlock) and set its **opacity** to
   about 50% so you can trace over it. Add a white background layer underneath.
#. Make a **new layer**. With the **Brush** tool (small, hard brush, dark colour),
   roughly trace the main outlines of the object.
#. Make another new layer, **hide** the first drawing (click its eye) and trace the
   object again. Do not try to make it identical: small differences make the
   lines wiggle.
#. Repeat until you have about **10 drawing layers**.
#. Optional: cut out the photo with the **Magic Wand** (select the background,
   then **Select > Inverse** and **Add a mask**) and set its opacity back to 100%,
   so the drawing can turn into the real photo at the end.
#. Open the **Timeline** and choose **Create Frame Animation**. Make one frame per
   drawing layer, showing only that drawing in each frame.
#. Set the frame delay to about **0.1 seconds**, and the last frame (the photo) to
   about 1 second. Press **play**.
#. Export with **File > Export > Save for Web (Legacy)**, choose **GIF** and set
   looping to **Forever**.

----

Check your understanding
------------------------

.. mcqgroup::
   :show-instant-feedback:
   :enable-instant-feedback:
   :shuffle-questions:

   .. multichoice::

      How do you open the Timeline panel?

      [x] Window > Timeline | Yes. All panels can be found in the Window menu.
      [ ] File > Timeline | Not in the File menu.
      [ ] Layer > Timeline | Not in the Layer menu.
      [ ] Image > Animation | Not quite.

   .. multichoice::

      Which layer appears in **front** of all the others?

      [x] The layer at the top of the Layers panel | Yes.
      [ ] The layer at the bottom of the Layers panel | That one is at the back.
      [ ] The layer with the longest name | Names do not change the order.
      [ ] The layer you made first | Not necessarily.

   .. multichoice::

      What does each frame in a frame animation remember? (Choose **all** that are correct.)

      [x] Which layers are visible | Correct.
      [x] Where each layer is positioned | Correct.
      [x] Each layer's opacity | Correct.
      [ ] Which tool you were using | No. The tool is not saved in a frame.

   .. multichoice::

      Why should you save a **PSD** as well as a GIF?

      [ ] PSD files are smaller | PSD files are usually much bigger.
      [x] The PSD keeps your layers and frames so you can edit them later | Yes.
      [ ] Web browsers can only show PSD files | Browsers show GIFs, not PSDs.
      [ ] GIFs cannot loop | GIFs can loop.

   .. multichoice::

      Which looping option do most GIFs use?

      [ ] Once | The GIF would play once and stop.
      [ ] 3 times | Possible, but not the usual choice.
      [x] Forever | Yes.
      [ ] Never | Then it would not play.

   .. multichoice::

      In the blinking face, why is frame 1 shown for 2 seconds and frame 2 for only 0.1 seconds?

      [x] Real eyes stay open for a while and blink very quickly | Yes. Timing makes it look natural.
      [ ] So the file is smaller | Delay does not change file size much.
      [ ] Photoshop will not allow equal delays | It will.
      [ ] It does not matter | Try equal delays: it looks strange.

.. ordering:: text
   :no-indent:

   Load the picture files into a stack of layers
   Open the Timeline and choose Create Frame Animation
   Set up the layers for frame 1
   Duplicate the frame and change the layers for frame 2
   Set the delay for each frame and choose Forever
   Save a PSD, then export the GIF with Save for Web
