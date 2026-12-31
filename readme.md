![Hari L • Mechanical Engineering, Robotics and Computational Mechanics](profile/header.svg)

[![Portfolio](profile/portfolio.svg)](https://defaulte-r.github.io/portfolio/)  [![LinkedIn](profile/linkedin.svg)](https://www.linkedin.com/in/haril2019/)  [![Email](profile/email.svg)](mailto:harilogesh2019@gmail.com)

**Mechanical engineering student at Saveetha Engineering College, Tamil Nadu.**

I work on vehicle design, robotics simulation, and open-source engineering software. I like starting with a physical question, working out the expected result, and turning it into a test.

One example came from Gazebo. Can a robot turn in place while its odometry reports zero rotation? At a wheel speed of just **1.2 mm/s**, I reproduced exactly that. My [swerve drive pull request](https://github.com/gazebosim/gz-math/pull/958) shows the calculation and regression test. Following maintainer feedback, I replaced the threshold-based solver with a direct analytical least-squares solution and tested slow turns while driving. I also addressed a related [tracked-vehicle odometry rewind bug](https://github.com/gazebosim/gz-sim/pull/4535), with an integration test that seeks backwards in simulation time.

## Selected open-source contributions

| Project | What I worked on |
| --- | --- |
| **Gazebo** | [Preventing duplicate timestamps from changing wheel odometry](https://github.com/gazebosim/gz-math/pull/952) (merged) and [consistent angle comparisons](https://github.com/gazebosim/gz-math/pull/959) |
| **SymPy** | [Order-dependent torsional deflection in 3D beams](https://github.com/sympy/sympy/pull/32135) and [removing loads at shared positions on arches](https://github.com/sympy/sympy/pull/32136) |
| **LibreCAD** | [Resizable directory and preview panes in the Library Browser](https://github.com/LibreCAD/LibreCAD/pull/3437) · Merged |
| **GRASS GIS** | [Handling singular matrices during 3D terrain rotation](https://github.com/OSGeo/grass/pull/8558) |
| **Dora** | [Including the Husky robot’s MuJoCo model in Python wheels](https://github.com/dora-rs/dora-hub/pull/129) |

![Public pull requests over the rolling last 365 days, current status counts, monthly bars and daily activity.](profile/activity.svg)

<!-- pr-activity:start -->
### Recently updated pull requests

| Repository / PR | Contribution | Status | Updated (UTC) |
| --- | --- | --- | --- |
| [gazebosim/gz-sim#4535](https://github.com/gazebosim/gz-sim/pull/4535) | Fix TrackedVehicle odometry after simulation time rewind | Open | 2026-12-31 |
| [gazebosim/gz-math#958](https://github.com/gazebosim/gz-math/pull/958) | Preserve slow rotation in SwerveDriveOdometry | Open | 2026-12-31 |
| [gazebosim/gz-math#959](https://github.com/gazebosim/gz-math/pull/959) | Use consistent equality tolerance for Angle inclusive comparisons | Open | 2026-12-31 |
| [su2code/SU2#3197](https://github.com/su2code/SU2/pull/3197) | Reject unsupported MARKER\_SHROUD usage in rigidly moving fluid zones | Closed | 2026-12-31 |
| [gazebosim/gz-math#952](https://github.com/gazebosim/gz-math/pull/952) | Prevent duplicate timestamps from modifying drive odometry state | Merged | 2026-12-30 |
| [sympy/sympy#32136](https://github.com/sympy/sympy/pull/32136) | physics.continuum\_mechanics: Preserve shared load positions in Arch.remove\_load | Open | 2026-12-30 |
| [sympy/sympy#32135](https://github.com/sympy/sympy/pull/32135) | physics.continuum\_mechanics: Fix order-dependent torsional deflection in Beam3D | Open | 2026-12-30 |
| [sympy/sympy#32130](https://github.com/sympy/sympy/pull/32130) | physics.units: Share get\_dimensional\_expr between dimension and unit systems | Open | 2026-12-30 |

<!-- pr-activity:end -->

[All pull requests ↗](https://github.com/pulls?q=is%3Apr+author%3ADEFAULTE-R+sort%3Aupdated-desc)

## Engineering projects

**SAEISS BAJA 2027 · Design and simulation lead**  
I lead chassis design and structural analysis for our off-road vehicle. I use finite element analysis to compare roll cage tube sizes under frontal, side, rollover, and torsional loads.

**SENTINEL · LTTS TECHgium**  
My team is developing a retrofit monitoring system for rotating machinery. We’re combining vibration, temperature, motor current, and shaft speed to distinguish developing faults from normal changes in operating conditions.

## Tools and credentials

![C++, Python, Rust, Linux, SOLIDWORKS and Ansys](profile/tools.svg)

- **Software** — C++, Python, CMake, GoogleTest, Git, Linux
- **Design and analysis** — PTC Creo, Autodesk Fusion, SOLIDWORKS, Ansys Mechanical
- **Certifications** — SOLIDWORKS Design Associate (CSWA), Simulation Associate (CSWA-S), Additive Manufacturing Associate (CSWA-AM), and 3DEXPERIENCE 3DSwymer – Associate

