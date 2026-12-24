# Runs while Magisk / KernelSU / APatch installs the module.
PKG=com.studiowildcard.wardrumstudios.ark
WANT_VER=152

ui_print "- ArkModLoader $(cat "$MODPATH/VERSION") for ARK Mobile"

[ "$ARCH" = "arm64" ] || abort "! An arm64 device is required (this one: $ARCH)"
[ "$API" -ge 24 ] 2>/dev/null || abort "! Android 7.0 or newer is required"

# Zygisk: built into Magisk, or ZygiskNext (KernelSU / APatch).
if [ "$KSU" = "true" ] || [ "$APATCH" = "true" ]; then
  if [ -d /data/adb/modules/zygisksu ] && [ ! -f /data/adb/modules/zygisksu/disable ]; then
    ui_print "- Zygisk: ZygiskNext found"
  else
    ui_print "! KernelSU/APatch need the ZygiskNext module, mods will not load without it"
  fi
else
  Z=$(magisk --sqlite "SELECT value FROM settings WHERE key='zygisk'" 2>/dev/null)
  case "$Z" in
    *value=1*) ui_print "- Zygisk is on" ;;
    *) if [ -d /data/adb/modules/zygisksu ]; then
         ui_print "- Zygisk: ZygiskNext found"
       else
         ui_print "! Zygisk is OFF: turn it on in the Magisk settings and reboot"
       fi ;;
  esac
fi

# The game can also be installed after the module.
if pm path "$PKG" >/dev/null 2>&1; then
  VER=$(dumpsys package "$PKG" 2>/dev/null | grep -m1 -o 'versionCode=[0-9]*' | cut -d= -f2)
  if [ "$VER" = "$WANT_VER" ]; then
    ui_print "- ARK Mobile 2.0.29 found"
  else
    ui_print "! ARK Mobile build $VER found, the loader is made for 2.0.29 ($WANT_VER)"
  fi
else
  ui_print "! ARK Mobile is not installed yet"
fi

set_perm_recursive "$MODPATH" 0 0 0755 0644

ui_print "- Reboot and start the game: MODS is in the main menu."
ui_print "  Do not add the game to the Magisk DenyList."
