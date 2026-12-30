# .apkPulse

**Get deep into Android apps.**

A Python-based Android and Java application inspection and security analysis tool.

**Version:** 1.0.7  
**Development Status:** Under Development

---

## About the Developer

Hi! I'm a 15-year-old developer interested in Python, Java, Linux and Android application security.

I started developing .apkPulse to learn more about Android applications, APK structures, Java code and application security analysis.

I use JADX as the decompiler instead of developing a decompiler from scratch. This allows me to focus on building my own analysis tools, source code explorer and monitoring features.

.apkPulse is an independent project and is currently under active development.

---

## Current Features

### 1. APK Scanner

- Scan APK files using the `scan` command.
- Validate APK file paths and extensions.
- Check whether the specified APK file exists.
- Find APK files inside the Downloads directory.
- Display discovered APK files and directory information.

### 2. JADX Source Explorer

- Browse decompiled Android application source code.
- Explore Java packages, directories and files.
- Open Java files directly inside the built-in code viewer.
- Open multiple JADX output directories in separate tabs.
- Navigate through the source directory structure.
- Java syntax highlighting.

Supported syntax highlighting:

- Keywords
- Strings
- Comments
- Annotations
- Numbers
- Types

### 3. Terminal Interface

- Command-based interaction.
- Built-in help menu.
- APK discovery through the `ls` command.
- APK scanning through the `scan` command.
- Launch the JADX Source Explorer using `.apkSource`.

---

## Requirements

- Python 3
- JDK 17 or newer
- JDK 25 recommended
- JADX
- Required Python dependencies

---

## Installation

### 1. Install Java

On Debian-based Linux distributions:

```bash
sudo apt update
sudo apt install openjdk-25-jdk
```

JDK 17 or newer is required.

### 2. Install Python Dependencies

```bash
pip install customtkinter rich
```

Install any additional dependencies required by the scanner modules.

### 3. Install JADX

Download or build JADX from its official repository:

https://github.com/skylot/jadx

Make sure the JADX executable is available on your system.

---

## Usage

Start .apkPulse:

```bash
python3 main.py
```

### Available Commands

| Command | Description |
|---|---|
| `--help` | Display available commands |
| `ls` | Find APK files |
| `scan <path>` | Scan an APK file |
| `.apkSource` | Open the JADX Source Explorer |
| `exit` | Exit .apkPulse |

### Find APK Files

Use:

```text
ls
```

**Important:** The current APK discovery directory is configured as:

```text
/home/berat/İndirilenler
```

This is the developer's local Downloads directory.

If you use .apkPulse on another system, update the directory configuration in `find_files.py` to match your own Downloads directory.

### Scan an APK

Example:

```text
scan /path/to/application.apk
```

Enter the full APK file path.

### Explore Decompiled Source Code

First, decompile your APK using JADX:

```bash
jadx -d ~/Downloads/apkPulse-test application.apk
```

Then launch the source explorer:

```text
.apkSource
```

Select the JADX output directory containing the `sources` folder.

**Important:** .apkPulse currently uses JADX for decompilation. It does not implement its own decompiler. You must decompile the APK with JADX before browsing its Java source files.

---

## Testing

.apkPulse has been tested using the AntennaPod Android application.

**Test Application:** AntennaPod

Official Website: https://antennapod.org/

The AntennaPod APK is not included in this repository. Users should obtain their own test APK from an appropriate official or trusted source.

---

## Planned Features

The following features are planned for future releases.

### 1. Multi-Format File Analysis

.apkPulse is planned to support additional Java and Android-related file formats instead of being limited to APK files.

| File Format | Description | Status |
|---|---|---|
| `.apk` | Android application package analysis | Implemented |
| `.jar` | Java archive analysis | Planned |
| `.java` | Java source code analysis | Planned |
| `.dex` | Android Dalvik bytecode analysis | Planned |
| `.aar` | Android library archive analysis | Planned |
| `.class` | Compiled Java class analysis | Planned |

Each format will have its own dedicated analysis module to handle format-specific inspection.

### 2. FileTracker

An Android file activity monitoring component inspired by Microsoft Process Monitor (ProcMon).

Planned capabilities:

- Monitor observable Android file activity.
- Display file paths and file operations.
- Identify the application responsible for observed events.
- Display timestamps and event information.
- Inspect file access activity.
- Filter and organize collected events.

### 3. NetworkTracker

An Android network activity analysis component.

Planned capabilities:

- Display application network connections.
- Identify destination IP addresses.
- Identify domains and DNS queries.
- Display destination ports and network protocols.
- Monitor network activity during application execution.
- Display sent and received traffic statistics.
- Separate target application traffic from other Android application traffic.
- Display information about which servers applications connect to.

Network monitoring will distinguish between:

- Target Application Traffic
- Other Android Applications Traffic
- Android Device Traffic

### 4. Android Virtual Machine Integration

Planned integration with:

- QEMU
- KVM
- ADB

Planned capabilities:

- Manage an Android virtual machine.
- Run Android applications in a controlled testing environment.
- Connect to the virtual machine using ADB.
- Support runtime application analysis.
- Integrate FileTracker and NetworkTracker with the testing environment.

### 5. Security Analysis Improvements

Additional planned analysis capabilities:

- Application permission inspection.
- Package information.
- Application version information.
- Exported Android components.
- Static URL, IP and domain discovery.
- Additional application security indicators.

---

## Development Roadmap

| Feature | Status |
|---|---|
| APK Scanner | Implemented |
| APK File Discovery | Implemented |
| JADX Integration | Implemented |
| JADX Source Explorer | Implemented |
| Java Code Viewer | Implemented |
| Java Syntax Highlighting | Implemented |
| JAR Analysis | Planned |
| Java Source Analysis | Planned |
| DEX Analysis | Planned |
| AAR Analysis | Planned |
| CLASS Analysis | Planned |
| FileTracker | Planned |
| NetworkTracker | Planned |
| QEMU/KVM Integration | Planned |
| ADB Integration | Planned |

---

## Disclaimer

.apkPulse is an independent educational and application security analysis project.

It is designed for inspecting applications and performing authorized security analysis on applications and devices you own or have permission to test.

Some planned features are not yet implemented. Functionality, interfaces and supported file formats may change as development continues.

## License

See the `LICENSE` file for licensing information.
