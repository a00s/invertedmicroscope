# 3D-printed inverted microscope

A DIY transmitted-light microscope designed for a Creality K1C. The slide rests on a flat stage, the illumination comes from above, and a 20× objective and USB camera look up from below. It is designed for experimenting with brightfield imaging, lighting and slide chambers such as the U-Slide.

| Assembled microscope in use | Stage micrometer scale on the laptop screen |
|:---:|:---:|
| ![Assembled microscope in use](docs/images/microscope-in-use.png) | ![Stage micrometer scale on the laptop screen](docs/images/micrometer-screen.png) |

![CAD preview of the assembled inverted microscope, with the illumination above the stage and the objective and camera below](docs/images/microscope-assembly.png)

**Project files** · [Seven-plate Creality Print project](Microscopio_K1C.3mf) · [Interactive 3D viewer](Microscopio_3D.html)

Download the 3MF and open it as a project in Creality Print. Download the HTML and open it locally in a browser to rotate the model and try the adjustments offline. The viewer controls are in Portuguese. The full English assembly tutorial is below.

[Printed kit](#what-comes-in-the-printable-kit) · [Hardware and optics](#what-you-supply) · [Printing](#printing) · [Illustrated assembly](#illustrated-assembly) · [First focus](#first-focus) · [Troubleshooting](#troubleshooting)

## How it works

The star LED shines down through one or two adjustable condenser lenses and a six-position aperture disk. The specimen sits directly on the stage and can be moved by hand in X and Y. The objective and camera share a moving carriage. Once their spacing is set, the fine-focus wheel moves them together while the stage and illumination stay in place.

The lower condenser lens has its own height-adjustment knob. This changes how the light is concentrated at the specimen. The aperture disk selects a physical opening of **1, 2, 3, 5 or 9 mm**. The disk clicks into each position, with the diameter marked on the rim.

Open **Detalhe do foco** in the [3D viewer](Microscopio_3D.html) to see the tower mount and moving carriage.

## What comes in the printable kit

The [3MF project](Microscopio_K1C.3mf) contains **45 printable pieces on twelve plates**. Of these, **39 are PLA parts** and **6 are TPU springs**. The TPU pieces are three alternative pairs. Install one pair and keep the others for fitting. The lenses, camera, LED and metal hardware are supplied separately.

| Plate | Material | Count | Printed pieces |
| --- | --- | ---: | --- |
| 1 | PLA | 4 | Lower column, upper column, two splice plates |
| 2 | PLA | 1 | Base with two ballast pockets |
| 3 | PLA | 5 | Flat XY stage, camera fork guides and three lighting knobs |
| 4 | PLA | 2 | Camera stop ring and spare focus wheel |
| 5 | PLA | 6 | Two lens rings, optional condenser holder, LED arm, LED tray and LED retainer |
| 6 | PLA | 5 | Aperture support, rear knob, lower condenser holder, guide and knob |
| 7 | TPU | 6 | Two springs each at 2.2, 2.7 and 3.2 mm |
| 8 | PLA | 3 | Tower guide with wheel cage, carriage shoe and RMS holder |
| 9 | PLA | 1 | Short MD500 camera fork |
| 10 | PLA | 4 | Two extended MD500 bridges and two telescoping light shields |
| 11 | PLA | 1 | Aperture disk with experimental darkfield position |
| 12 | PLA | 7 | Optional 55 mm LWL7B focus conversion, 0.12 mm layers |

### Optional metal focus rail

Measured assembly height is 7.97 mm. Each rear lip is 1.02 mm thick with 0.45 mm clearance to the base. Deburr and check for rubbing before loading.

Download the [offline viewer](Microscopio_3D.html) and select **Detalhe do foco**. Select **Desmontar carrinho** and drag the slider to see how the purple clamps secure the orange shoe. Uncheck **Guia metálica LWL7B** to compare with the printed guide in the original assembly illustrations. The metal rail and block use simplified geometry. For an existing microscope print only plate 12. Check shoe supports in the slicer. Supply eight extra M4 × 16 screws and nuts.

1. Support the optics. Detach the RMS holder at its two screws and remove the tower guide. Keep the M5 hardware, wheel and tower screws. Seat the two tower nuts below the new rail bed.
2. Center the block on its rail. Seat its four-hole face in the shoe. Fit the side clamps behind the metal edges with nuts facing the tower. With the RMS holder still off, install two M4 × 16 screws from the front per clamp (11 mm apart). Tighten gradually in a cross pattern just until play disappears. Avoid bending the thin lips. Check clearance behind the lips.
3. Fit the M5 screw and locknut, insert the wheel hex up and start threading with the rail still free. Remove one orange plug at a time while keeping the block captive. Rest the rail on the cradle and fit both bridges with two M4 × 16 each and nuts behind. The raised stop goes at the top. Tighten evenly without bending the rail.
4. Install the spacer under the two M4 × 20 heads behind the tower. Check that the screw tips clear the rail. Test 6 mm unloaded with the wheel. Stop if it binds or rocks. Reattach the RMS holder with its original screws and check alignment without a slide.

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
| M4 × 20 screws | 27 | 14 for the base, column splice and stage. 4 for the lighting and aperture hardware and 2 for the tower focus guide. 2 for camera calibration, 2 for the camera fork guides, 2 for the LED retainer and 1 socket-head screw for the lower condenser height knob. |
| M4 × 16 screws | 7 | Four for the camera bridges, two for the RMS holder and one for the aperture axle |
| M4 × 12 screws | 4 | Two per condenser retaining ring |
| M4 hex nuts | 32 | Frame and rail fasteners, camera calibration, condenser retaining rings, lower condenser adjuster, aperture axle and LED retainer |
| Thin M4 washers | 5 | Four for the lighting and aperture arms and one for the aperture disk axle |
| Countersunk M5 × 50 screw | 1 | Main focus lead screw |
| M5 hex nuts | 2 | One locks the lead screw to the carriage and one fits inside the focus wheel |

Use **PLA** for the frame and mechanisms and **TPU** for the camera springs. Matte black PLA is useful for the light shields. Have the hex keys or drivers that fit your screws, a small spanner, and ballast for the base pockets. A deburring tool is useful for cleaning the first layer around sliding fits and holes.

### Photos of the reference parts

These are the original parts and caliper measurements used to size the printed holders. The 20× objective shown in the CAD preview is a modeled reference.

**AmScope MD500 camera**

![Six photos of the MD500 showing the sensor, USB socket, body and caliper measurements](docs/images/md500-photos.jpg)

**Convex condenser lenses**

![Two photos showing the lens diameter and thickness measured with calipers](docs/images/lenses-photos.jpg)

**20× objective**

| Overall length | Thread measurement |
|:---:|:---:|
| ![Overall length](docs/images/objetiva-comprimento.png) | ![Thread measurement](docs/images/objetiva-rosca.png) |
| Body diameter | Previous assembly under the stage |
| ![Body diameter](docs/images/objetiva-corpo.png) | ![Previous assembly under the stage](docs/images/objetiva-montagem.png) |

Plate 10 adds 32 mm of camera drop. For an assembled microscope, reuse the RMS holder, camera stop ring, fork guides, fork, springs and fasteners.

**Star LED**

![Three photos showing the LED face, the star board underside and the caliper thickness measurement](docs/images/star-led-photos.jpg)

The printed cartridge is removable for LED replacement. The red and blue in the CAD view indicate the two contact paths.

![Exploded CAD view of the LED cartridge, with the star LED, retainer, screws and contact paths](docs/images/led-cartridge.png)

## Printing

The assembled column is **433 mm** tall and the base measures **172 × 176 mm**. The column prints in two flat sections. The longest section is **213 mm**, and the base is **38 mm** tall as oriented for printing. The project is arranged for the K1C's **220 × 220 × 250 mm** build volume. [Creality K1 series specifications](https://www.creality.com/compare/compare-k1-flagship-series)

1. Download the [3MF](Microscopio_K1C.3mf). Open it as a **project** in Creality Print so all twelve plates and their part names load. Check that the selected printer is a K1C with a **0.4 mm nozzle**.
2. Select the plate you intend to print, then slice and inspect its preview. Pay particular attention to the long columns on plate 1 and the internal RMS thread on plate 8. The columns are already oriented flat. On plate 8, the guide and carriage are laid out with the direction of travel parallel to the bed so the layer lines on the sliding faces follow the travel. The separate RMS holder prints with the threaded bore vertical. Reuse an existing Ø36 × 9 mm M5 wheel, or print a replacement from plate 4.
3. Print **plates 1–6 and 8–11 in PLA**. Check the MD500 nose in the stop ring from plate 4 and the objective in the RMS holder from plate 8. Start the objective thread with your fingers and stop if it binds.
4. Load **TPU for plate 7**. When sending the plate to a single-nozzle printer, make sure the TPU in the slicer is mapped to the material actually loaded in the printer. Print the springs as pairs and mark their heights before mixing them. The 2.2 mm pair is the first one to try.
5. Keep each plate's parts together until assembly. Remove any brim or first-layer lip from bolt holes, guide slots, the sliding fork and the faces that mate at the column seam. Clean the sliding surfaces before checking their fit.

If you only want a first image, build the frame, stage and camera carriage first. An external light can stand in for the full illumination stack during the [first focus test](#first-focus).

## Illustrated assembly

Lay out the parts on a clean table with the [fastener list](#fasteners-materials-and-tools) nearby. Read each illustration from left to right. The left panel shows the whole microscope in light gray, with the part being installed highlighted in orange at its final location. The right panel zooms in on the connection.

[Frame](#frame) · [Stage and guides](#stage-and-fixed-guides) · [Focus assembly](#tower-mounted-focus-assembly) · [Camera](#removable-camera) · [Light shields](#light-shields) · [Condenser and aperture](#condenser-lenses-and-aperture) · [LED](#led-cartridge)

### Before you start

- **Front** means the side where the slide extends away from the column and where you stand to use the microscope. **Rear** means the side with the adjustment knobs and splice plates. Left and right are given from the front.
- Make three piles for the **M4 screws**, labeled 12, 16 and 20 mm. Set aside the countersunk M5 × 50 screw and its two nuts.
- Test one M4 nut in a rear knob. Its flats should sit in the hex recess so the nut turns with the knob. Each rail mount uses one M4 × 20 through the arm from the front, then the thin washer and knob at the rear.
- Keep the camera, glass lenses and objective wrapped until their mounting steps. Start screws by hand, align the parts, and tighten just enough to remove movement. The screws that enter printed pilot holes need light hand pressure.
- Creality Print uses the original Portuguese part names. Use the table to match similar-looking pieces to the drawings.

| Part in this guide | Label in Creality Print | How to recognize it |
| --- | --- | --- |
| Lower column | `Coluna inferior` | Long column section with the foot that fits the base socket |
| Upper column | `Coluna superior` | Column section with four fixed stage holes and the lighting slot above them |
| Splice plates | `Chapa da emenda 1` and `2` | Two short flat plates with four holes each |
| Tower guide | `Guia da torre com berço fixo M5` | Fixed dovetail guide with integrated wheel cage |
| RMS holder and shoe | `Porta-objetiva RMS com eixo vertical` and `Sapata do foco com braço M5` | Two bolted pieces, printed in their own orientations |
| Moving bridge | `Ponte longa esquerda da MD500` and `Ponte longa direita da MD500` | Slotted support for camera spacing |
| Camera stop ring | `Anel da MD500 com batente axial` | Ring with a Ø23.65 mm entry bore and a shoulder stop for the MD500 |
| Camera fork and guides | `Forquilha inferior com trava de dedo` and `Guias inferiores da forquilha da MD500` | Fork has a release tab, and the guide piece has two tracks for the fork |
| Lower and upper condenser holders | `Porta-lente 1 Ø25` and `Porta-lente 2 Ø25` | Holder 1 fits the height-adjustment guide. Holder 2 bolts directly to the rail. |
| Aperture disk | `Disco do diafragma · campo escuro e cinco aberturas` | Five numbered openings and an Ø9/7 mm darkfield mask |

### Frame

#### 01. Place the lower column in the base

![Place the lower column in the base](docs/images/assembly/01-base-column.png)

**Parts**

Base (plate 2) and lower column (plate 1).

Set the base flat. Face the long slot toward you and the raised ribs away from you. Lower the column foot into the socket.

**Check**

The two fixing holes line up.

#### 02. Fasten the lower column

![Fasten the lower column](docs/images/assembly/02-base-bolts.png)

**Parts**

2 × M4 × 20 screws and 2 × M4 nuts.

Insert both screws from the front. Hold the nuts through the rear access holes and tighten the screws alternately.

**Check**

The column foot stays seated when gently nudged. Secure ballast in the two pockets.

#### 03. Place the upper column

![Place the upper column](docs/images/assembly/03-stack-column.png)

**Parts**

Upper column (plate 1).

Hold the upper section above the lower one with both flat slotted faces toward you. Set the upper section on the seam and keep supporting it.

**Check**

The front faces and the two rear ribs line up.

#### 04. Fit the two splice plates

![Fit the two splice plates](docs/images/assembly/04-rear-splices.png)

**Parts**

2 splice plates (plate 1), 8 × M4 × 20 screws and 8 × M4 nuts.

Hold both plates across the rear seam, with two holes above and two below. Feed each screw from the front and start its rear nut. Tighten alternately across the seam.

**Check**

The seam is closed. A straightedge sits flat across the front.

### Stage and fixed guides

#### 05. Bolt on the stage

![Bolt on the stage](docs/images/assembly/05-stage.png)

**Parts**

Stage (plate 3), 4 × M4 × 20 screws and 4 × M4 nuts.

Hold the stage against the four fixed holes. Put the flat slide surface up and the wide part of the opening underneath. Start all four screws from the front, then tighten in opposite corners.

**Check**

The stage lies flat and the top opening is the smaller Ø19 mm end.

### Tower-mounted focus assembly

![Front and rear views of the focus guide, wheel, RMS holder and extended bridges](docs/images/focus-carriage.png)

1. Seat two M4 nuts in the front guide. Fit the M5 × 50 screw in the carriage and lock it with a nut. Press the other M5 nut into the focus wheel.
2. Slip the wheel into its cage from the side. Slide the carriage onto the guide from above and turn the wheel to engage the screw.
3. Attach the guide to the existing slot in the upper column with two M4 × 20 screws from the rear. Check that the carriage moves freely before installing the optics.
4. Attach the RMS holder to the shoe with two M4 × 16 screws and nuts. Attach the two extended camera bridges to the RMS holder with two M4 × 16 screws per side.

#### 13. Thread in the objective

![Thread in the objective](docs/images/assembly/13-objective.png)

**Parts**

20× finite-tube objective.

Lower the carriage. Insert the objective into the RMS holder from above and start it by hand. Stop if the threads bind.

**Check**

The front lens points up toward the stage.

### Removable camera

#### 14. Fix the camera stop ring to both bridges

![Stop ring and calibration screws in the long bridge slots](docs/images/assembly/14-camera-ring.png)

Set the MD500 slider to **−27 mm** for the illustrated starting position. Measure from the objective shoulder to the underside of the stop ring where the camera body seats. The **77.5 mm** dimension excludes the distance to the sensor. The full adjustment range is **45.5–89.5 mm** with the shields removed.

![77.5 mm between the objective shoulder and the MD500 stop](docs/images/md500-spacing.png)

Use the symmetric ring from plate 4, two M4 × 20 screws and two nuts. Fit one screw in each slot and seat the printed locating bosses in the slots. Slide both sides of the ring together while setting camera height, then tighten the screws.

#### 15. Fasten the fork tracks below the ring

![Fasten the fork tracks below the ring](docs/images/assembly/15-fork-tracks.png)

**Parts**

Fork guides (plate 3) and 2 × M4 × 20 screws.

Hold the guide piece against the underside of the ring. Face the open ends of both tracks toward you. Insert the two screws through the ring into the guides.

**Check**

The empty fork slides in from the front.

#### 16. Fit the two soft springs

![Fit the two soft springs](docs/images/assembly/16-springs.png)

**Parts**

Camera fork (plate 9) and the matching 2.2 mm TPU pair (plate 7).

Press one TPU spring into each of the two holes in the fork. The flexible pad faces up. Try this pair first and keep the two taller pairs for fit adjustment.

#### 17. Lift the camera up to its stop

![Lift the camera up to its stop](docs/images/assembly/17-camera.png)

**Parts**

AmScope MD500, with the USB cable unplugged.

Hold the sensor end upward. Push the narrow nose into the ring from below until the wider shoulder touches the underside. Keep holding the camera for the next step.

#### 18. Slide in the fork until it clicks

![Slide in the fork until it clicks](docs/images/assembly/18-latch-fork.png)

**Parts**

Camera fork with the TPU springs installed.

While holding the camera up against its stop, push the fork in from the front. Release your hand slowly after the tab clicks. Plug in USB with enough slack to follow the carriage.

**Check**

The shoulder stays against the stop. Use the thinnest spring pair that holds it there.

To remove the camera, unplug USB, support the body, press the fork tab inward and pull the fork forward. Leave the two calibration screws on the bridges tight.

### Light shields

![The same camera position before and after fitting the extended telescoping shields](docs/images/assembly/20-seat-tubes.png)

After calibrating the camera height, nest the extended shields from plate 10. Rest the narrow shield on the camera ring and slide the wide shield up onto the neck under the RMS holder. The long shields fit from −39 to −20 mm on the viewer’s camera scale (70.5–89.5 mm shoulder to stop). Remove them to adjust outside this range.

### Condenser lenses and aperture

#### 21. Mount the aperture support

![Mount the aperture support](docs/images/assembly/21-aperture-support.png)

**Parts**

Aperture support and rear knob (plate 6), 1 × M4 × 20, thin washer and M4 nut.

Place the arm in the upper column slot closest to the stage. Fit the screw from the front and washer and knob from behind. Start near 307 mm above the underside of the base.

#### 22. Fit the aperture disk

![Fit the aperture disk](docs/images/assembly/22-aperture-disk.png)

**Parts**

Aperture disk (plate 11), M4 × 16 axle, thin washer and M4 nut.

Turn the support over so its detent points down. Fit the disk under the support with its markings facing down. Reuse the axle, washer and nut. Tighten until the disk sits flat and still turns. Check clearance to the slide.

**Check**

Each click lines up one position with the front tab. The dash marks the experimental darkfield setting. Its central mask is 1.2 mm thick and the aperture has a beveled edge. Test contrast with the objective installed.

#### 23. Mount the guide for the lower condenser

![Mount the guide for the lower condenser](docs/images/assembly/23-lower-condenser-guide.png)

**Parts**

Lower condenser guide (plate 6), rear knob (plate 3), M4 × 20, thin washer and M4 nut.

Fasten the guide to the rail just above the aperture. Leave space so the disk and guide can move independently. Start with the lower condenser assembly near the 330 mm position shown in the viewer.

#### 24. Install the lower condenser height screw

![Install the lower condenser height screw](docs/images/assembly/24-height-screw.png)

**Parts**

M4 nut, M4 × 20 socket-head screw and side knob (plate 6).

Press the nut into the top of the hex pocket. Thread the screw upward into it from below, then press the side knob onto the screw head.

#### 25. Slide the lower condenser holder into the guide

![Slide the lower condenser holder into the guide](docs/images/assembly/25-lower-condenser-holder.png)

**Parts**

Lower condenser holder, labeled `Porta-lente 1 Ø25` (plate 6).

Feed the rectangular tongue in from above. Lower the holder until it rests on the M4 screw tip.

**Check**

Turning the side knob now raises or lowers this holder.

#### 26. Place the lower lens in its recess

![Place the lower lens in its recess](docs/images/assembly/26-lower-lens.png)

**Parts**

One Ø25 mm convex lens.

Hold the lens by its edge and set it flat in the lower holder. Use a thin soft rim shim if the lens rattles.

#### 27. Fit the lower lens retaining ring

![Fit the lower lens retaining ring](docs/images/assembly/27-lower-lens-retainer.png)

**Parts**

One retaining ring (plate 5), 2 × M4 × 12 screws and 2 × M4 nuts.

Place the ring over the lens. Start both screws, then tighten alternately until the glass stays seated under light pressure.

#### 28. Mount the upper condenser holder

![Mount the upper condenser holder](docs/images/assembly/28-upper-lens-arm.png)

**Parts**

Upper holder, labeled `Porta-lente 2 Ø25` (plate 5), rear knob (plate 3) and one M4 rail fitting set.

Place this arm above the lower condenser and below the LED. Fit the M4 × 20 from the front, then washer and knob from behind. Leave room for both rear knobs.

#### 29. Place the upper lens in its recess

![Place the upper lens in its recess](docs/images/assembly/29-upper-lens.png)

**Parts**

Second Ø25 mm convex lens, if using both condensers.

Hold the glass by its edge and lower it into the upper holder. Use the same light-pressure fit as the lower lens.

#### 30. Fit the upper lens retaining ring

![Fit the upper lens retaining ring](docs/images/assembly/30-upper-lens-retainer.png)

**Parts**

Remaining retaining ring (plate 5), 2 × M4 × 12 screws and 2 × M4 nuts.

Put the ring over the lens. Start both screws by hand and tighten them alternately with light pressure.

### LED cartridge

#### 31. Mount the LED support

![Mount the LED support](docs/images/assembly/31-led-arm.png)

**Parts**

LED arm with integrated lens holder (plate 5), Ø25 mm condenser lens, rear knob (plate 3), M4 × 20, thin washer and M4 nut.

Fit the arm above the lower condenser. Insert the screw from the front, then fit the washer and rear knob. Seat the Ø25 mm lens in the arm before fitting the LED tray. Sight through the stage opening to align the LED arm with the lower condenser. The intermediate condenser holder can be fitted if using a third lens.

#### 32. Set the LED tray on its support

![Set the LED tray on its support](docs/images/assembly/32-led-tray.png)

**Parts**

Recessed LED tray (plate 5).

Place the tray over the support opening with the two cable channels facing the accessible side. Line up the two retaining screw holes.

#### 33. Seat the star LED with its emitter down

![Seat the star LED with its emitter down](docs/images/assembly/33-star-led.png)

**Parts**

Star LED board and its contacts, if using the built-in light.

Set the star-shaped board in the tray with the emitter pointing at the specimen. Match the board pads to the two contact paths and use the polarity marks on your LED.

#### 34. Secure the LED retainer

![Secure the LED retainer](docs/images/assembly/34-led-retainer.png)

**Parts**

Printed retainer (plate 5), 2 × M4 × 20 screws and 2 × M4 nuts.

Put the retainer over the board with its tabs on the edges. Insert the screws from above, hold the nuts below, and tighten evenly.

**Check**

The emitter is visible through the bottom opening with the power off.

An external lamp is enough for the first focus test. For a powered cartridge, use wiring, a compatible driver and cooling appropriate to the actual LED.

### First focus

1. **Check the camera feed.** Turn on the computer's live view for the MD500. With a light above the stage, cover and uncover the stage opening. The image should get darker and brighter.
2. **Choose a simple target.** Put a high-contrast test slide over the hole. Start with a thin coverslip facing the objective below the stage. For the U-Slide reference build, the two faces differ: roughly 0.9 mm slide glass on one side and a 0.13–0.16 mm coverslip on the other. The 0.17 objective is intended for a thin coverslip facing down toward it. Check that the chamber can sit in that orientation without leaking.
3. **Set the optical spacing.** Start at −27 mm on the MD500 slider. The viewer starts at **77.5 mm from the objective shoulder to the camera stop**. Adjust the camera in the slot and tighten both screws, alternating sides, once the image is in focus.
4. **Bring the carriage to the sample.** Start with the objective lowered. Turn the wheel in small increments and watch the gap between the objective and slide from the side.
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
| The empty carriage binds | Check the two faces of the dovetail for burrs and make sure the guide sits flat against the tower. |
| The fine-focus wheel spins freely | Check that the M5 nut is seated in the wheel and engaged with the lead screw. |
| The camera has a gap below its stop | Check that the nose is fully inserted, both TPU springs are fitted, and the fork tab is latched. Try the next spring height if the current pair leaves play. |
| The fork is hard to insert or remove | Unplug USB, support the camera, check the tracks for a first-layer lip, then try the thinner spring pair. Press the release tab inward before pulling the fork forward. |
| The live image is black | Check the camera feed first, then the light above the stage, the selected aperture and the alignment of the holes. Open the aperture to 9 mm for the initial test. |
| The field is lit but never becomes sharp | Start with a simple high-contrast slide and a thin coverslip facing the objective. Check the camera spacing and the actual objective working distance before moving closer to the glass. |
| The image shifts when the USB cable moves | Give the cable more slack and make sure the camera fork is latched. Check that the two screws holding the camera stop ring to the bridge are tight. |
| The lower condenser does not move with its side knob | Confirm that the nut is trapped in the printed guide and that the holder's tongue rests on the end of the M4 screw. Check for rubbing against the aperture assembly or the lens above. |
| The lighting is bright in the center and dark at the edges | Use the larger aperture, align the LED and lens centers, and compare the field while changing the lower condenser height. Test with one condenser before adding the second. |

**Validation so far.** The print layout was checked in Creality Print, and the adjustment paths and clearances were checked in CAD. Verify real part fit, camera retention, focus, image quality and illumination on the assembled microscope.

[Notas originais em português](LEIA-ME.md)
