ZX LAUNCHER

<p align="center">   <img src="App-logo-3.jpg" alt="ZX LAUNCHER logo" width="180" /> </p>

<p align="center">   <strong>ZX LAUNCHER — Minecraft: Java Edition on Android</strong><br />   A branded Android launcher maintained by the ZX studio. </p>

Project

ZX LAUNCHER brings Minecraft: Java Edition profile management, accounts, versions, mod loaders, game files, themes and launcher tools together in an Android app. It is based on open-source launcher projects; the interface and ZX branding have been customized for ZX LAUNCHER.

Current release target: 1.0.0
Release application ID: 
Debug application ID: 

Highlights

Minecraft Java profiles and version selection.

Microsoft, Ely.by and offline account options supported by the upstream launcher core.

Vanilla and modded instances, including supported mod loaders.

Instance management for mods, resource packs, shader packs, worlds and files.

Bundled ZX LAUNCHER startup video.

Home screen with interactive 3D skin preview and profile selection.

Theme and wallpaper controls.

Local music playback.

ZX LAUNCHER and Fast Client Discord Rich Presence routing.

Download

Choose the universal full-runtime APK unless you specifically need an ABI split or no-runtime edition.

Do not install an APK from the Actions debug artifacts as the public release. Debug and release use different application IDs.

Android package and user data

ZX LAUNCHER 1.0.0 installs as ; the debug build installs as .debug. Android uses the application ID for app-private storage.

This is a new package identity. Earlier installations under net.al.aerixlauncher or net.kdt.pojavlaunch remain separate apps. Android does not automatically move private app data, accounts, preferences or runtimes. Use the launcher's supported import action for accessible game files and instances, and sign in again. Read the migration guide before removing an older install.

Team

LEONARDO DAS— Developer / Owner



Build

The Android project uses Gradle and JDK 21. Builds and release checks are run through GitHub Actions. See the Build and Release documentation.

Open-source licenses and attribution

ZX LAUNCHER is a remake and customized fork based on Aerix Launcher. This project was not written from scratch. The ZX team has continued development on top of Aerix Launcher's existing source code, adding our own ZX LAUNCHER branding, interface changes, features and integrations.

We openly acknowledge the original Aerix Launcher project and its authors/contributors. We do not claim ownership of their original work. ZX-specific changes are our additions; the underlying source code and third-party components remain subject to their respective authors' copyrights and license terms.

The project also contains or builds on components from PojavLauncher/MojoLauncher and Zalith Launcher 2, along with other open-source projects. We aim to preserve the original project names, required copyright notices, license files and attributions.

The top-level LICENSE file is the GNU Lesser General Public License v3.0 (LGPL-3.0). Individual upstream components may have their own license terms, which must also be followed. Please review the relevant license and notice files for the component you use.
