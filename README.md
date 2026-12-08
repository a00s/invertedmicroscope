# 3D-printed inverted microscope

A DIY transmitted-light microscope designed for a Creality K1C. The slide rests on a flat stage, the illumination comes from above, and a 20× objective and USB camera look up from below. It is designed for experimenting with brightfield imaging, lighting and slide chambers such as the U-Slide.

![CAD preview of the assembled inverted microscope, with the illumination above the stage and the objective and camera below](docs/images/microscope-assembly.png)

**Project files** · [Seven-plate Creality Print project](Microscopio_K1C.3mf) · [Interactive 3D viewer](Microscopio_3D.html) · [Portuguese assembly guide](LEIA-ME.md)

Download the 3MF and open it as a project in Creality Print. Download the HTML and open it locally in a browser to rotate the model and try the adjustments offline. The viewer controls and the detailed assembly guide are in Portuguese.

[Printed kit](#what-comes-in-the-printable-kit) · [Hardware and optics](#what-you-supply) · [Printing](#printing) · [Illustrated assembly](#illustrated-assembly)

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

The project is configured for a **0.4 mm nozzle**. Start with **plate 4** if you want to check the camera mount, objective thread and carriage fit before printing the full frame. Print **plates 1–6 in PLA** and load **TPU for plate 7**. Start with the **2.2 mm** spring pair and use the smallest pair that holds the camera shoulder against its stop with light pressure.

## Illustrated assembly

Lay out the pieces and sort the screws by length. The numbered callouts identify parts and the arrows show assembly directions. Some drawings show only the section of the column you are working on.

### 1. Seat the lower column

![Lower column lowered into the base socket and two M4 screws inserted from the front](docs/images/assembly/01-seat-column.png)

| Callout | Part |
| --- | --- |
| 1 | Lower column, plate 1 |
| 2 | Base socket, plate 2 |
| 3 | Two M4 × 20 screws and two M4 nuts |

Place the base on a flat surface. Lower the column into the socket with the adjustment slot facing the stage side. Insert the screws from the front of the socket and secure the nuts from the rear access holes. Add ballast to the base pockets and secure it so it cannot shift.

### 2. Join the column halves

![Rear view of the upper column, two splice plates and their screws](docs/images/assembly/02-join-column.png)

| Callout | Part |
| --- | --- |
| 1 | Upper column, plate 1 |
| 2 | Two splice plates, plate 1 |
| 3 | Eight M4 × 20 screws and eight M4 nuts |

Hold the upper section against the lower one with the two front faces flush. Place one splice plate on each side of the rear channel, spanning the seam. Start all eight fasteners from the front, then tighten them evenly while holding the two sections in alignment.

### 3. Fit the stage and the two guide arms

![Stage, upper focus arm and lower optical guide approaching their mounting positions on the column](docs/images/assembly/03-stage-and-guides.png)

| Callout | Part |
| --- | --- |
| 1 | Stage, plate 3, with four M4 × 20 screws and nuts |
| 2 | Upper focus arm, plate 4 |
| 3 | Lower optical guide, plate 4 |
| 4 | Two rear knobs from plate 3, each with an M4 nut and one M4 × 20 through the rail |

Fit the stage in the four fixed holes of the upper column, with the flat surface on top. Mount the two guides in the slotted rail below the stage. As a starting point, place the bolt centers about **234 mm** and **192 mm** above the bottom of the base. Leave the guide knobs slightly loose until the carriage slides freely.

### 4. Assemble the moving focus carriage

![RMS holder, bridge, lead screw, wheel and retaining cage separated for assembly](docs/images/assembly/04-focus-carriage.png)

| Callout | Part |
| --- | --- |
| 1 | RMS holder and bridge, plate 4, joined by two M4 × 16 screws |
| 2 | Countersunk M5 × 50 screw and its locking M5 nut |
| 3 | Focus wheel, plate 4, with its captive M5 nut |
| 4 | Wheel cage, plate 4, fixed with two M4 × 12 screws |

1. Fasten the bridge to the left side of the RMS holder. With the camera bracket still off the bridge, feed the bridge through the lower guide and seat the RMS holder in the upper guide.
2. Slide the carriage by hand, align the two fixed guides and tighten their rear knobs. The bridge should travel without binding.
3. Insert the M5 screw through the right-hand ear of the RMS holder and secure it with a nut under the ear. Press the second M5 nut into the focus wheel with the pocket facing up. Capture the wheel in the cage under the upper guide arm, then turn the wheel until the screw engages.
4. Check the motion before installing the objective. Thread the objective into the RMS holder from above once you have confirmed the thread fit.

### 5. Mount and release the camera

![Camera stop ring, lower guides, TPU spring fork and removable MD500](docs/images/assembly/05-camera-and-fork.png)

| Callout | Part |
| --- | --- |
| 1 | Camera stop ring, plate 4, with two calibration screws on the bridge |
| 2 | Fork guides, plate 3, fixed to the stop ring with two M4 × 20 screws |
| 3 | Sliding fork, plate 3, with two TPU springs from plate 7 |
| 4 | AmScope MD500 |

Bolt the stop ring to the bridge with two **M4 × 20** screws and nuts. These set the camera height on the bridge. Fasten the fork guides under the ring. Fit the **2.2 mm TPU spring pair** first, then try taller pairs only if the camera shoulder remains loose against the stop.

Insert the MD500 from below until its shoulder contacts the ring. Hold it there while you slide the fork in from the front until its tab clicks. The center of the fork leaves room for the USB connector. To remove the camera, unplug USB, support the body from below, press the tab inward and pull the fork forward. The calibration screws stay in place.

### 6. Add the telescoping light shields

![Outer and inner light shields shown beside the gap between the objective and camera](docs/images/assembly/06-light-shields.png)

| Callout | Part |
| --- | --- |
| 1 | Wide upper shield, plate 5 |
| 2 | Narrow lower shield, plate 5 |
| 3 | Neck beneath the RMS holder |

Slide the narrow shield into the wide shield. Fit the pair between the camera and RMS holder, with the narrow shield resting on the camera ring around the nose. Raise the wide shield onto the neck beneath the objective holder. If it slips, use a small removable strip as a friction shim. Confirm the shields can telescope through the range used for camera calibration.

### 7. Fit the lighting stack

![Four adjustable lighting supports shown in order from the LED down to the aperture disk](docs/images/assembly/07-lighting-stack.png)

| Callout | Part |
| --- | --- |
| 1 | LED support and cartridge, plate 5 |
| 2 | Upper condenser lens and holder, plate 5 |
| 3 | Lower condenser holder and side height knob, plate 6, with its retaining ring from plate 5 |
| 4 | Click-stop aperture disk and support, plate 6 |

Mount the arms in the order shown, with the LED at the top and the disk closest to the stage. Each arm uses an **M4 × 20**, a thin washer and a rear knob containing an M4 nut. Seat each lens in its recess and install its retainer with two **M4 × 12** screws and nuts. Keep the pressure on the glass light.

Fit the lower-lens M4 nut into its guide, insert the **M4 × 20 socket-head screw** from below and press the height knob over the screw head. The moving lens holder rests on the screw tip. Use the rear rail knob for coarse height and the side knob for fine adjustment. Mount the aperture disk with an **M4 × 16**, washer and nut. Set the nut so the disk turns and the tab clicks into each position.

### 8. Fit the LED cartridge

![Exploded LED cartridge showing the recessed tray, contact paths, LED and retainer](docs/images/assembly/08-led-cartridge.png)

| Callout | Part |
| --- | --- |
| 1 | Recessed LED tray, plate 5 |
| 2 | Two contact paths, shown in red and blue |
| 3 | Star LED with emitter facing the specimen |
| 4 | LED retainer, plate 5, with two M4 × 20 screws and nuts |

Place the tray on the LED support. Fit the star board with the emitter facing down and secure its edge with the retainer. The two channels leave space for the electrical contacts. Verify polarity on your own LED before wiring it. The printed parts provide the mechanical mount. The driver, wiring and any cooling are separate.

### First focus

1. Place a high-contrast test slide directly over the stage opening and illuminate it from above.
2. Use the camera slot on the bridge for the initial objective-to-camera spacing. Start near the position shown in the 3D viewer, then calibrate with the live image and tighten the two camera adjustment screws.
3. Keep the objective clear of the glass as you raise the whole carriage. Turn the M5 wheel to fine-focus. It moves the camera and objective together while the stage and illumination stay in place.
4. Adjust the lower condenser height and select an aperture. Check objective clearance before sliding the sample sideways.

See the [detailed Portuguese guide](LEIA-ME.md) for tolerances, setup notes and source regeneration. The illustrations show the CAD design. Check physical fit, motion and optical performance on the assembled instrument.

**Validation so far.** The print layout was checked in Creality Print, and the adjustment paths and clearances were checked in CAD. Verify real part fit, camera retention, focus, image quality and illumination on the assembled microscope.
