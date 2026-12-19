#include "runtime.h"
#include "wm.h"
#include <stdio.h>

int main(void) {
    rt_init(true, 1, NULL);
    if (screen_w != 640 || screen_h != 480 || !screen_fixed) {
        printf("screen is %dx%d fixed=%d\n", screen_w, screen_h, (int)screen_fixed);
        return 1;
    }
    if (!wm_fullscreen_hook) {
        printf("fullscreen hook not installed\n");
        return 1;
    }
    if (wm_fullscreen_hook(0) != -1) {
        printf("headless should keep the default fullscreen rule\n");
        return 1;
    }
    bool was_headless = plat_headless;
    plat_headless = false;
    int rule = wm_fullscreen_hook(0);
    plat_headless = was_headless;
    if (rule != 0) {
        printf("windowed should stay windowed for the native menu bar\n");
        return 1;
    }
    plat_shutdown();
    return 0;
}
