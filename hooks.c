/* Factory is a 640x480 game with a menu-driven startup and several separate Mac windows
 * (dialogs and the status strip). Present it on a fixed 640x480 Mac screen and keep native
 * windows windowed so the native menu bar and the game's separate windows stay usable. */
#include "runtime.h"
#include "wm.h"

static int factory_fullscreen(uint32_t w) {
    (void)w;
    if (plat_headless) return -1;   /* keep headless/scripted runs on the default path */
    return 0;                       /* the File and Game menus live in the native menu bar */
}

void factory_init(void) {
    screen_w = 640;
    screen_h = 480;
    screen_fixed = true;
    wm_fullscreen_hook = factory_fullscreen;
}
