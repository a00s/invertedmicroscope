# 3D-printed inverted microscope

A DIY transmitted-light microscope designed for a Creality K1C. The slide rests on a flat stage, the illumination comes from above, and a 20× objective and USB camera look up from below. It is designed for experimenting with brightfield imaging, lighting and slide chambers such as the U-Slide.

![CAD preview of the assembled inverted microscope, with the illumination above the stage and the objective and camera below](docs/images/microscope-assembly.png)

**Project files** · [Seven-plate Creality Print project](Microscopio_K1C.3mf) · [Interactive 3D viewer](Microscopio_3D.html)

Download the 3MF and open it as a project in Creality Print. Download the HTML and open it locally in a browser to rotate the model and try the adjustments offline. The viewer controls are in Portuguese. The full English assembly tutorial is below.

[Printed kit](#what-comes-in-the-printable-kit) · [Hardware and optics](#what-you-supply) · [Printing](#printing) · [Illustrated assembly](#illustrated-assembly) · [First focus](#first-focus) · [Troubleshooting](#troubleshooting)

## How it works

The star LED shines down through one or two adjustable condenser lenses and a six-position aperture disk. The specimen sits directly on the stage and can be moved by hand in X and Y. The objective and camera share a moving carriage. Once their spacing is set, the fine-focus wheel moves them together while the stage and illumination stay in place.

The lower condenser lens has its own height-adjustment knob. This changes how the light is concentrated at the specimen. The aperture disk selects a physical opening of **3, 5, 7, 10, 14 or 18 mm**. The disk clicks into each position, with the diameter marked on the rim.

![CAD detail of the focus carriage connecting the objective and USB camera](docs/images/focus-carriage.png)

## What comes in the printable kit

The [3MF project](Microscopio_K1C.3mf) contains **40 printable pieces on seven plates**. Of these, **34 are PLA parts** and **6 are TPU springs**. The TPU pieces are three alternative pairs. Install one pair and keep the others for fitting. The lenses, camera, LED and metal hardware are supplied separately.

| Plate | Material | Count | Printed pieces |
| --- | --- | ---: | --- |
| 1 | PLA | 4 | Lower column, upper column, two splice plates |
| 2 | PLA | 1 | Base with two ballast pockets |
| 3 | PLA | 8 | Flat XY stage, camera fork guides, sliding camera fork, five rear knobs for the lower carriage guide, upper focus arm, lower lens, upper lens and LED arm |
| 4 | PLA | 7 | Camera stop ring, lower optical guide, moving bridge, upper focus arm, RMS objective holder, wheel cage, fine-focus wheel |
| 5 | PLA | 8 | Upper and lower telescoping light shields, two lens-retaining rings, upper condenser holder, LED support arm, LED tray, LED retainer |
| 6 | PLA | 6 | Aperture disk, disk support arm, rear aperture knob, lower condenser holder, lower condenser guide, lower condenser height knob |
| 7 | TPU | 6 | Two springs each at 2.2, 2.7 and 3.2 mm |

## What you supply

### Optics and illumination

| Item | Quantity and fit |
| --- | --- |
| USB microscope camera | 1 AmScope MD500, its USB cable, and a computer that can display the camera feed. The mount is sized around the MD500 eyepiece nose and body shoulder. [AmScope MD500](https://amscope.com/products/md500) |
| Objective | 1 finite-tube **20×/0.40, 160/0.17** objective. The printed holder assumes an **RMS** thread of 20.32 mm × 36 TPI. Verify your objective's actual thread and working distance. [Nikon MicroscopyU objective specifications](https://www.microscopyu.com/microscopy-basics/microscope-objective-specifications) |
| Condenser lenses | 1 or 2 convex lenses. The holders are sized for **Ø25 mm** lenses. The reference lenses were listed at **36 mm focal length**. |
| LED | 1 LED on a **nominal 20 mm star board**. For powered operation, supply suitable wiring, a compatible driver and any cooling required by your LED. For the first focus test, use an external light source above the stage. |
| Test specimen | Start with a high-contrast slide and a thin coverslip facing the objective. Confirm that your slide chamber can be used in that orientation. |

### Fasteners, materials and tools

The counts below cover the assembly shown, including both condenser lenses, the LED support and the aperture disk.

| Hardware | Count | Where it goes |
| --- | ---: | --- |
| M4 × 20 screws | 27 | 14 for the base, column splice and stage. 6 for the rail-mounted arms. 2 for camera calibration, 2 for the camera fork guides, 2 for the LED retainer and 1 socket-head screw for the lower condenser height knob. |
| M4 × 16 screws | 3 | 2 for the carriage bridge and 1 for the aperture disk axle |
| M4 × 12 screws | 6 | 4 for the two condenser retaining rings and 2 for the main focus wheel cage |
| M4 hex nuts | 30 | Frame and rail fasteners, camera calibration, condenser retaining rings, lower condenser adjuster, aperture axle and LED retainer |
| Thin M4 washers | 7 | One for each of the six rail-mounted arms and one for the aperture disk axle |
| Countersunk M5 × 50 screw | 1 | Main focus lead screw |
| M5 hex nuts | 2 | One locks the lead screw to the carriage and one fits inside the focus wheel |

Use **PLA** for the frame and mechanisms and **TPU** for the camera springs. Matte black PLA is useful for the light shields. Have the hex keys or drivers that fit your screws, a small spanner, and ballast for the base pockets. A deburring tool is useful for cleaning the first layer around sliding fits and holes.

### Photos of the reference parts

These are the original parts and caliper measurements used to size the printed holders. The 20× objective shown in the CAD preview is a modeled reference.

**AmScope MD500 camera**

![Six photos of the MD500 showing the sensor, USB socket, body and caliper measurements](docs/images/md500-photos.jpg)

**Convex condenser lenses**

![Two photos showing the lens diameter and thickness measured with calipers](docs/images/lenses-photos.jpg)

**Star LED**

![Three photos showing the LED face, the star board underside and the caliper thickness measurement](docs/images/star-led-photos.jpg)

The printed cartridge is removable for LED replacement. The red and blue in the CAD view indicate the two contact paths.

![Exploded CAD view of the LED cartridge, with the star LED, retainer, screws and contact paths](docs/images/led-cartridge.png)

## Printing

The assembled column is **433 mm** tall and the base measures **172 × 176 mm**. The column prints in two flat sections. The longest section is **213 mm**, and the tallest individual print is a **112 mm** light shield. The project is arranged for the K1C's **220 × 220 × 250 mm** build volume. [Creality K1 series specifications](https://www.creality.com/compare/compare-k1-flagship-series)

1. Download the [3MF](Microscopio_K1C.3mf). Open it as a **project** in Creality Print so all seven plates and their part names load. Check that the selected printer is a K1C with a **0.4 mm nozzle**.
2. Select the plate you intend to print, then slice and inspect its preview. Pay particular attention to the long columns on plate 1 and the internal RMS thread on plate 4. The columns are already oriented flat.
3. Print **plates 1–6 in PLA**. To check fit before spending time on the whole frame, start with **plate 4** and try the MD500 nose in the stop ring and the objective in the RMS holder. Start the objective thread with your fingers and stop if it binds.
4. Load **TPU for plate 7**. When sending the plate to a single-nozzle printer, make sure the TPU in the slicer is mapped to the material actually loaded in the printer. Print the springs as pairs and mark their heights before mixing them. The 2.2 mm pair is the first one to try.
5. Keep each plate's parts together until assembly. Remove any brim or first-layer lip from bolt holes, guide slots, the sliding fork and the faces that mate at the column seam. Clean the sliding surfaces before checking their fit.

If you only want a first image, build the frame, stage and camera carriage first. An external light can stand in for the full illumination stack during the [first focus test](#first-focus).

## Illustrated assembly

Lay out the parts on a clean table with the [fastener list](#fasteners-materials-and-tools) nearby. The numbered callouts identify parts and the arrows show insertion directions. Some drawings crop the column to show the connection more clearly.

[1. Lower column](#1-seat-the-lower-column) · [2. Column splice](#2-join-the-column-halves) · [3. Stage and guides](#3-fit-the-stage-and-the-two-guide-arms) · [4. Focus carriage](#4-assemble-the-moving-focus-carriage) · [5. Camera](#5-mount-and-release-the-camera) · [6. Light shields](#6-add-the-telescoping-light-shields) · [7. Condenser and aperture](#7-fit-the-lighting-stack) · [8. LED cartridge](#8-fit-the-led-cartridge)

### Before you start

- **Front** means the side where the slide extends away from the column and where you stand to use the microscope. **Rear** means the side with the adjustment knobs and splice plates. Left and right are given from the front.
- Make three piles for the **M4 screws**, labeled 12, 16 and 20 mm. Set the longer **M5 × 50** screw and its two matching nuts aside for step 4. A countersunk screw has a conical head that sits flush in its matching hole.
- Test one M4 nut in a rear knob. Its flats should sit in the hex recess so the nut turns with the knob. Each rail mount uses one M4 × 20 through the arm from the front, then the thin washer and knob at the rear.
- Keep the camera, glass lenses and objective wrapped until their mounting steps. Start screws by hand, align the parts, and tighten just enough to remove movement. The screws that enter printed pilot holes need light hand pressure.
- Creality Print uses the original Portuguese part names. Use the table to match similar-looking pieces to the drawings.

| Part in this guide | Label in Creality Print | How to recognize it |
| --- | --- | --- |
| Lower column | `Coluna inferior` | Long column section with the foot that fits the base socket |
| Upper column | `Coluna superior` | Column section with four fixed stage holes and the lighting slot above them |
| Splice plates | `Chapa da emenda 1` and `2` | Two short flat plates with four holes each |
| Upper focus arm | `Braço fixo e guia do foco` | Fixed arm with the round RMS-holder guide and a side extension for the M5 wheel |
| Lower optical guide | `Guia inferior fixa do carro óptico` | Guide with a rectangular opening for the bridge |
| Moving bridge | `Ponte móvel entre objetiva e câmera` | Long narrow piece with the slot used to set camera height |
| Camera stop ring | `Anel da MD500 com batente axial` | Ring that locates the shoulder of the MD500 |
| Camera fork and guides | `Forquilha inferior com trava de dedo` and `Guias inferiores da forquilha da MD500` | Fork has a release tab, and the guide piece has two tracks for the fork |
| Lower and upper condenser holders | `Porta-lente 1 Ø25` and `Porta-lente 2 Ø25` | Holder 1 fits the height-adjustment guide. Holder 2 bolts directly to the rail. |
| Aperture disk | `Disco do diafragma · seis aberturas` | Round disk with six different hole sizes and engraved numbers |

### 1. Seat the lower column

![Lower column lowered into the base socket and two M4 screws inserted from the front](docs/images/assembly/01-seat-column.png)

| Callout | Part |
| --- | --- |
| 1 | Lower column, plate 1 |
| 2 | Base socket, plate 2 |
| 3 | Two M4 × 20 screws and two M4 nuts |

1. Put the base flat on the table with the tall socket at the rear. The ballast pockets are on either side of the open area in front of the socket.
2. Turn the lower column so its flat slotted face looks toward the front and the reinforcing ribs face the rear. Lower the foot into the socket until the two fixing holes line up. If the foot stops early, lift it out and check the bottom corners for a printing lip or debris.
3. Insert the two M4 × 20 screws through the front face of the socket. Hold the nuts at the rear access holes and start both screws by hand. Tighten them alternately while the column is fully seated.
4. Put ballast in the base pockets and secure it so it cannot shift. Leave the space directly below the camera clear for the USB plug and camera removal.

**Checkpoint.** With one hand holding the base, gently nudge the lower column. The foot should stay seated and the base should sit flat.

### 2. Join the column halves

![Rear view of the upper column, two splice plates and their screws](docs/images/assembly/02-join-column.png)

| Callout | Part |
| --- | --- |
| 1 | Upper column, plate 1 |
| 2 | Two splice plates, plate 1 |
| 3 | Eight M4 × 20 screws and eight M4 nuts |

1. Hold the upper section on top of the lower one. The slots face the same way, the front faces meet flush, and the reinforcing ribs continue up the back.
2. Put one four-hole splice plate on each side of the rear channel. Each plate bridges the joint with two holes above it and two below it.
3. Insert the eight M4 × 20 screws from the front and start the rear nuts. If a hole is hard to align, loosen the neighboring screw, hold the seam flush and restart it by hand.
4. Tighten the screws a little at a time, alternating between the two splice plates. Press a straightedge against the front face across the seam to check alignment.

**Checkpoint.** The seam should be closed and the upper column should have no obvious twist. Fix alignment now so the carriage guides will be easier to line up later.

### 3. Fit the stage and the two guide arms

![Stage, upper focus arm and lower optical guide approaching their mounting positions on the column](docs/images/assembly/03-stage-and-guides.png)

| Callout | Part |
| --- | --- |
| 1 | Stage, plate 3, with four M4 × 20 screws and nuts |
| 2 | Upper focus arm, plate 4 |
| 3 | Lower optical guide, plate 4 |
| 4 | Two rear knobs from plate 3, each with an M4 nut and one M4 × 20 through the rail |

1. Hold the stage against the four fixed holes in the upper column. Its flat slide surface faces up, and the **Ø30 mm flared opening** faces down toward the objective. Looking from above, you should see the smaller **Ø19 mm** opening.
2. Start the four M4 × 20 screws and rear nuts. Tighten them in alternating corners while the stage sits flat against the column.
3. Place the upper focus arm directly below the stage. Its large round guide lies on the optical axis, and its M5 wheel extension is on your right. Put an M4 × 20 through the arm into the slot. Fit a thin washer and the rear knob with its captive M4 nut.
4. Put the lower optical guide on the slot beneath the upper arm. Its rectangular opening lines up with the long bridge on your left. Use the same screw, washer and rear-knob order.
5. As a starting point, set the upper and lower guide bolt centers about **234 mm** and **192 mm** above the underside of the base. Tighten the two knobs just enough to hold the arms while you fit the carriage.

**Checkpoint.** Sight through the stage opening from above. The upper arm's circular guide should be centered below it. The lower guide's rectangular opening should be off to the left.

### 4. Assemble the moving focus carriage

![RMS holder, bridge, lead screw, wheel and retaining cage separated for assembly](docs/images/assembly/04-focus-carriage.png)

| Callout | Part |
| --- | --- |
| 1 | RMS holder and bridge, plate 4, joined by two M4 × 16 screws |
| 2 | Countersunk M5 × 50 screw and its locking M5 nut |
| 3 | Focus wheel, plate 4, with its captive M5 nut |
| 4 | Wheel cage, plate 4, fixed with two M4 × 12 screws |

1. Put the printed RMS holder on the table with its threaded opening up. Fasten the top of the bridge to the **left** of the RMS holder with two M4 × 16 screws. The long slot points down toward the place where the camera will sit.
2. Hold the assembly above the fixed arms. Feed the bridge down through the rectangular lower guide. At the same time, lower the round part of the holder into the upper guide, with its small locating tab in the matching notch. Leave the camera ring off for now.
3. Move the empty carriage up and down by hand. If it binds, loosen the rear guide knobs slightly, let the carriage align the guides, and retighten them while it is moving freely.
4. Drop the **M5 × 50 countersunk screw** into the holder's right-hand extension from above. Fit one M5 nut below that extension so the screw stays attached to the moving holder. Put the other M5 nut in the hex recess of the focus wheel, with the recess facing up.
5. Place the wheel in its printed cage under the upper arm. Fasten the cage with the two **M4 × 12** screws. Support the carriage, bring the M5 screw tip to the nut and turn the wheel by hand until the threads engage. Stop and realign the screw if it takes force to start.
6. Turn the wheel slowly in both directions. The carriage and screw should move vertically as the wheel stays in the cage. A standard coarse M5 screw moves it **0.8 mm per turn**. The design has about **6 mm** of fine travel. Use the upper rail mount for coarse positioning and the wheel for small moves.
7. Lower the carriage before installing the objective. Introduce the objective from above and turn it by hand into the RMS holder. Confirm the thread fit and keep the front lens away from the stage and glass.

**Checkpoint.** A quarter turn of the focus wheel should move the carriage a small visible amount, about **0.2 mm**, without turning the objective holder. If the direction reverses with a little free play, approach final focus from the same direction each time.

### 5. Mount and release the camera

![Camera stop ring, lower guides, TPU spring fork and removable MD500](docs/images/assembly/05-camera-and-fork.png)

| Callout | Part |
| --- | --- |
| 1 | Camera stop ring, plate 4, with two calibration screws on the bridge |
| 2 | Fork guides, plate 3, fixed to the stop ring with two M4 × 20 screws |
| 3 | Sliding fork, plate 3, with two TPU springs from plate 7 |
| 4 | AmScope MD500 |

1. Put two M4 × 20 screws through the camera stop ring's side bracket and the bridge slot. Fit the nuts on the other side. The ring must sit flat against the bridge. Its Ø23.55 mm bore receives the camera nose from below. Place it near the bottom of the slot as shown in the viewer, then tighten enough to hold it for assembly. These are the **camera calibration screws**.
2. Align the two fork tracks beneath the ring, with their open ends facing the front of the microscope. Secure the guide assembly with the other two M4 × 20 screws through the ring. Check that the fork slides in and the tab engages while the camera is still out.
3. Push one matching pair of TPU springs into the two holes in the fork. Begin with **2.2 mm**. The springs contact the camera near the bottom edges, and the slot between them clears the USB connector.
4. Unplug the camera. Lift it into the stop ring from below, sensor end up, until the shoulder of the wider body meets the underside of the ring. Orient the USB socket and hold the camera there while sliding the fork in from the front. Press lightly until its tab clicks.
5. Check that the camera shoulder still touches the ring when you let go. Use a taller pair only if it can drop away from the stop. If the fork takes more than light finger pressure, withdraw it and check the spring height and orientation.
6. Plug the USB cable in and leave a relaxed bend so it can move with the camera. Turn the focus wheel slowly through the range you plan to use and check that the cable can follow without pulling the camera sideways or touching the base. At the reference camera position the bare rear of the MD500 is estimated to be 46 mm above the base surface. Actual plug length and bend clearance depend on the USB cable.
7. To remove the MD500 later, unplug the cable, support the camera with one hand, press the fork tab inward and pull the fork out toward you. Lower the camera straight down. To reinstall it, lift it back to the same stop, slide the fork in again and reconnect USB. Keep the two calibration screws on the bridge tight during removal and reinstallation.

**Checkpoint.** With the fork latched, the camera should sit against its stop and remain in place when you gently take the weight off your hand.

### 6. Add the telescoping light shields

![Outer and inner light shields shown beside the gap between the objective and camera](docs/images/assembly/06-light-shields.png)

| Callout | Part |
| --- | --- |
| 1 | Wide upper shield, plate 5 |
| 2 | Narrow lower shield, plate 5 |
| 3 | Neck beneath the RMS holder |

1. Identify the **wide upper shield** by the small collar at one end. That collar faces up toward the RMS holder. The **narrow lower shield** has a wider foot that faces down toward the camera ring.
2. Push the narrow shield into the open end of the wide shield so the pair is short enough to fit between the camera ring and the objective holder. Place the narrow shield down around the camera's nose, resting its foot on the printed ring.
3. Slide the wide shield up until its Ø28.28 mm collar locates on the Ø28 mm neck below the RMS holder. If the collar slides back down, a thin removable shim at that joint can hold it.
4. Check that there is overlap between the shields at your chosen camera spacing and that neither shield bottoms out. Withdraw the shields while setting the initial camera spacing if they limit your access.

**Checkpoint.** Looking through the empty path with the camera removed, the two tubes should share the same centerline and the center should be clear.

### 7. Fit the lighting stack

![Four adjustable lighting supports shown in order from the LED down to the aperture disk](docs/images/assembly/07-lighting-stack.png)

| Callout | Part |
| --- | --- |
| 1 | LED support and cartridge, plate 5 |
| 2 | Upper condenser lens and holder, plate 5 |
| 3 | Lower condenser holder and side height knob, plate 6, with its retaining ring from plate 5 |
| 4 | Click-stop aperture disk and support, plate 6 |

1. Lay out the four supports in vertical order. From top to bottom they are **LED, upper lens, lower lens, aperture disk**. The four supports use the column slot above the stage. Insert one M4 × 20 through the back of each support from its front side. Fit the thin washer and knob behind the column.
2. Put the disk support closest to the stage. Pass its M4 × 16 axle through the center of the disk and support, with the engraved numbers facing up. Fit the washer and nut. Tighten until the disk sits flat and still turns easily. Rotate it to the next click. Read the number at the front tab and check that the corresponding hole is centered over the support opening.
3. Fit the lower condenser guide above the disk. Push an M4 nut down into the hex pocket in that guide. Thread the M4 × 20 socket-head screw up into the nut from below, then press the small side knob over the screw head. Lower the moving condenser holder into the guide from above until it rests on the screw tip.
4. Seat each nominal Ø25 mm lens in its Ø25.45 mm recess. The reference lens was listed at about 6.5 mm thick. If a lens rattles, add a thin soft shim at its rim. Put the retaining ring over it and fit two M4 × 12 screws and nuts. Tighten the two sides alternately with light finger pressure. The lens should sit flat in its recess without rocking.
5. Use the **rear knob** to set the starting height of the lower condenser assembly. Start close to the viewer's reference positions of **307 mm for the aperture arm** and **330 mm for the lower holder**, measured from the underside of the base. Now turn the **side knob** to make small changes, about **0.7 mm per turn** with a standard M4 screw, across roughly **6 mm** of designed travel.
6. Fit the upper condenser holder and then the LED arm above it. Leave enough distance between the arms for their brackets and rear knobs to move independently. Align the open centers with the hole in the stage.

**Checkpoint.** Turn the disk through all six positions and turn the lower-lens height knob through a small range. The lower lens should move without the disk, upper lens or LED support moving with it.

### 8. Fit the LED cartridge

![Exploded LED cartridge showing the recessed tray, contact paths, LED and retainer](docs/images/assembly/08-led-cartridge.png)

| Callout | Part |
| --- | --- |
| 1 | Recessed LED tray, plate 5 |
| 2 | Two contact paths, shown in red and blue |
| 3 | Star LED with emitter facing the specimen |
| 4 | LED retainer, plate 5, with two M4 × 20 screws and nuts |

1. Place the printed tray on top of the LED support. Its main hole should line up with the passage through the support.
2. Hold the star board above the tray with its small central emitter pointing down at the stage. Set the board in the circular seat and check that the emitter is visible through the bottom opening.
3. Align the board's contact pads with the two channels. Use the marks on your LED board to identify polarity. The diagram colors identify the two routes through the tray.
4. Put the retainer above the star board with its small tabs pressing on the board edge. Insert two M4 × 20 screws from above, hold the nuts underneath, and tighten evenly. The board should be held at its edges, with its emitter unobstructed.
5. For a first focus test you can leave the cartridge unpowered and aim an external light down through the stage. For the built-in LED, choose a driver and cooling arrangement appropriate to the actual LED and keep its electrical contacts insulated from one another.

**Checkpoint.** Look up through the opening from below with the LED off. The emitter should be visible in the center and the retainer should leave its light path clear.

### First focus

1. **Check the camera feed.** Turn on the computer's live view for the MD500. With a light above the stage, cover and uncover the stage opening. The image should get darker and brighter.
2. **Choose a simple target.** Put a high-contrast test slide over the hole. Start with a thin coverslip facing the objective below the stage. For the U-Slide reference build, the two faces differ: roughly 0.9 mm slide glass on one side and a 0.13–0.16 mm coverslip on the other. The 0.17 objective is intended for a thin coverslip facing down toward it. Check that the chamber can sit in that orientation without leaking.
3. **Set the optical spacing.** Start near the viewer's reference spacing, about **154 mm from the objective shoulder to the estimated sensor plane**. Treat this as a starting point for the MD500. The objective's **160 mm** marking specifies a mechanical tube length. Use the MD500 slot on the bridge to adjust the actual image spacing. Keep the objective clear of the glass, support the camera mount if you loosen its screws, and retighten both screws when you have found a working position.
4. **Bring the carriage to the sample.** Starting low, support the carriage while you set its coarse height. Watch the gap between the objective and the slide from the side. Tighten the arm before using the fine-focus wheel. Raise the carriage in small steps and stop before the objective can touch the glass.
5. **Fine-focus with the main wheel.** Watch a dark edge or line in the live image as you turn the wheel. Go a little past the best image only if there is safe clearance, then approach the best position from the same direction to take up any play in the mechanism.
6. **Tune the lighting separately.** Begin with one condenser and a wide aperture. Adjust the lower condenser height until the field is evenly lit, then try a smaller aperture and compare contrast. Add the upper lens later if you want to test the two-lens setup. Check objective clearance before moving the slide by hand.

### Viewer control names

| Portuguese control | What it shows |
| --- | --- |
| **Traseira** | Rear rail knobs and column fasteners |
| **Detalhe do foco** | How the main wheel moves the camera and objective together |
| **Encaixe da câmera** and **Retirar câmera** | How the fork releases and the camera exits below the stop ring |
| **Lente inferior** | How the side knob changes the lower condenser's height |
| **Diafragma** and **Abertura** | Which disk opening is centered on the axis |
| **LED desmontado** | LED, tray, contacts and retainer in their assembly order |

## Troubleshooting

| Symptom | What to check first |
| --- | --- |
| Lower column stops before seating | Remove the column and inspect the socket and foot for brim or a raised first layer. Check that the reinforcing ribs face rearward. |
| Stage shifts when touched | Check that the four stage screws and nuts sit against their faces and that the rear mounting face of the stage is flat against the column. |
| The empty carriage binds | Loosen both guide knobs slightly, slide the bridge through the full area by hand, and tighten with the guide faces aligned. Inspect the rectangular bridge slot and the round guide's locating notch for rough edges. |
| The fine-focus wheel spins freely | Check that the M5 nut is seated in the wheel, the opposite nut locks the screw to the carriage, and the lead screw has engaged the wheel nut. |
| The camera has a gap below its stop | Check that the nose is fully inserted, both TPU springs are fitted, and the fork tab is latched. Try the next spring height if the current pair leaves play. |
| The fork is hard to insert or remove | Unplug USB, support the camera, check the tracks for a first-layer lip, then try the thinner spring pair. Press the release tab inward before pulling the fork forward. |
| The live image is black | Check the camera feed first, then the light above the stage, the selected aperture and the alignment of the holes. Open the aperture to 18 mm for the initial test. |
| The field is lit but never becomes sharp | Start with a simple high-contrast slide and a thin coverslip facing the objective. Check the camera spacing and the actual objective working distance before moving closer to the glass. |
| The image shifts when the USB cable moves | Give the cable more slack and make sure the camera fork is latched. Check that the two screws holding the camera stop ring to the bridge are tight. |
| The lower condenser does not move with its side knob | Confirm that the nut is trapped in the printed guide and that the holder's tongue rests on the end of the M4 screw. Check for rubbing against the aperture assembly or the lens above. |
| The lighting is bright in the center and dark at the edges | Use the larger aperture, align the LED and lens centers, and compare the field while changing the lower condenser height. Test with one condenser before adding the second. |

**Validation so far.** The print layout was checked in Creality Print, and the adjustment paths and clearances were checked in CAD. Verify real part fit, camera retention, focus, image quality and illumination on the assembled microscope.

[Notas originais em português](LEIA-ME.md)
