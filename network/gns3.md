---
type: runbook
summary: GNS3 VM setup and VirtualBox/Hyper-V virtualization troubleshooting on Windows.
---

# GNS3 on Windows

## Using the GNS3 VM via VirtualBox and Nested Virtualization

- https://forums.virtualbox.org/viewtopic.php?t=99390

Error received when using VirtualBox:

```console
KVM acceleration cannot be used (/dev/kvm doesn't exist). You can turn off KVM support in the gns3_server.conf by adding enable_kvm = false to the [Qemu] section
```

Attempted fix by adding `enable_kvm = false` under `[Qemu]` in `~/.config/GNS3/gns_server.conf` did not work.

If WSL is installed, nested virtualization in VirtualBox may be blocked by Hyper-V. To disable Hyper-V for VirtualBox:

- Disable Hyper-V: `bcdedit /set hypervisorlaunchtype off`
  - Alt: Search for Windows Features and disable:
    - Hyper-V
    - Containers
    - Windows Virtualization Platform
    - Windows Subsystem for Linux
- Disable Windows Memory Integrity

## Alternative: Using Hyper-V for the GNS3 VM

```console
Error while listing vms: GNS3VM: The Windows account running GNS3 does not have the required permissions for Hyper-V
```

- Fix: run GNS3 as Administrator (https://www.gns3.com/community/support/hyper-v-error-while-listing-vms-do-not-have-the-required-permissons-for-hyper-v).
- Note: Watch disk space; had to move VMs and disks to secondary partition (`D:\`).

## Windows Terminal in GNS3

- https://github.com/GNS3/gns3-gui/issues/3193
