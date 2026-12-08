# 3D-printed inverted microscope

A DIY transmitted-light microscope designed for a Creality K1C. The slide rests on a flat stage, the illumination comes from above, and a 20× objective and USB camera look up from below. It is designed for experimenting with brightfield imaging, lighting and slide chambers such as the U-Slide.

![CAD preview of the assembled inverted microscope, with the illumination above the stage and the objective and camera below](docs/images/microscope-assembly.png)

**Project files** · [Seven-plate Creality Print project](Microscopio_K1C.3mf) · [Interactive 3D viewer](Microscopio_3D.html) · [Portuguese assembly guide](LEIA-ME.md)

Download the 3MF and open it as a project in Creality Print. Download the HTML and open it locally in a browser to rotate the model and try the adjustments offline. The viewer controls and the detailed assembly guide are in Portuguese.

## How it works

The star LED shines down through one or two adjustable condenser lenses and a six-position aperture disk. The specimen sits directly on the stage and can be moved by hand in X and Y. The objective and camera share a moving carriage. Once their spacing is set, the fine-focus wheel moves them together while the stage and illumination stay in place.

The lower condenser lens has its own height-adjustment knob. This changes how the light is concentrated at the specimen. The aperture disk selects a physical opening of **3, 5, 7, 10, 14 or 18 mm**. The disk clicks into each position, with the diameter marked on the rim.

![CAD detail of the focus carriage connecting the objective and USB camera](docs/images/focus-carriage.png)

## What you need

| Item | Design reference |
| --- | --- |
| USB microscope camera | **AmScope MD500**, with its USB cable and a computer that can display the camera feed. The mount is designed around the MD500 eyepiece nose and body shoulder. [AmScope MD500](https://amscope.com/products/md500) |
| Objective | One finite-tube **20×/0.40, 160/0.17** objective. The printed holder assumes an **RMS** thread of 20.32 mm × 36 TPI. Verify the thread and working distance on your objective. [Nikon MicroscopyU objective specifications](https://www.microscopyu.com/microscopy-basics/microscope-objective-specifications) |
| Condenser lenses | One or two convex lenses. The holders are sized for **Ø25 mm** lenses. The reference lenses were listed at **36 mm focal length**. |
| Illumination | One LED on a **nominal 20 mm star board**. The cartridge holds the LED mechanically. For powered operation, supply your own wiring, a compatible driver and any cooling required by the LED. A light source placed above the stage is enough for the initial focus test. |
| Fasteners | M4 × 12, 16 and 20 mm screws, M4 nuts and thin washers. Use an M4 × 20 socket-head screw for the lower-lens knob. The main focus wheel uses one **countersunk M5 × 50** screw and two M5 nuts. |
| Print materials | **PLA** for the frame and mechanisms. Matte black PLA is useful for the light shields. **TPU** for the two compliant camera supports. Use ballast in the base pockets to add stability. |
| Test specimen | Start with a high-contrast slide and a thin coverslip facing the objective. Confirm that your slide chamber can be used in that orientation. |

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

| Plate | Material | Contents |
| --- | --- | --- |
| 1 | PLA | Two column sections and their splice plates |
| 2 | PLA | Base with ballast pockets |
| 3 | PLA | Stage, adjustment knobs, and the camera fork and guides |
| 4 | PLA | Optical carriage, camera stop ring, guide arms and fine-focus wheel |
| 5 | PLA | Upper condenser arm, lens retaining rings, telescoping light shields and LED cartridge |
| 6 | PLA | Click-stop aperture disk and adjustable lower condenser holder |
| 7 | TPU | Three pairs of camera springs in different heights |

The project is configured for a **0.4 mm nozzle**. Start with **plate 4** if you want to check the camera mount, objective thread and carriage fit before printing the full frame. Load TPU for plate 7. Start with the **2.2 mm** spring pair and use the smallest pair that holds the camera shoulder against its stop with light pressure.

## Assembly and first image

Follow the [illustrated assembly guide](ASSEMBLY.md) for numbered parts, exploded views and insertion directions.

1. Bolt the two column sections together, fasten them to the base and fit the stage. Its **Ø19 mm** opening widens to **Ø30 mm** underneath for objective clearance.
2. Install the two carriage guides, bridge and M5 focus screw. Check that the carriage moves freely before fitting the objective and camera.
3. Slide the camera mount along the bridge to set the initial objective-to-camera spacing, then tighten the two calibration screws. The **160 mm** marking refers to mechanical tube length. Use the actual camera image to establish the sensor position.
4. Insert the MD500 from below until its shoulder contacts the stop. Slide the fork in until it latches. To remove the camera, unplug USB, support the camera and pull the fork out while pressing its tab. The calibration screws stay in place.
5. Put a high-contrast slide on the stage and illuminate it from above. Start with the objective lowered, raise the carriage slowly, then use fine focus. Check glass clearance before moving the slide by hand.
6. Add the condenser and aperture disk after getting the first image. Start with a wider opening and compare illumination across the field as you adjust lens height and aperture.

See the [Portuguese assembly guide](LEIA-ME.md) for fastener locations, alignment and the source regeneration commands. The parametric generator and viewer sources are in [`fonte/`](fonte/).

**Validation so far.** The print layout was checked in Creality Print, and the adjustment paths and clearances were checked in CAD. Verify real part fit, camera retention, focus, image quality and illumination on the assembled microscope.
