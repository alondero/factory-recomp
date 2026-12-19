#include "runtime.h"
#include <stdio.h>

int main(void) {
    rt_init(true, 1, NULL);
    plat_set_data_dir("build/unit-resource-data");
    uint32_t pname = mm_new_ptr(64);
    c_to_pstr("empty.pref", pname);
    PUSH32(pname);
    TRAP(0xA9B1);
    int err = (int16_t)RD16(LM_ResErr);
    if (err != 0) {
        printf("CreateResFile error %d\n", err);
        return 1;
    }
    FILE *f = fopen("build/unit-resource-data/.empty.pref.rsrc", "rb");
    if (!f) {
        printf("resource file missing\n");
        return 1;
    }
    fseek(f, 0, SEEK_END);
    long len = ftell(f);
    fclose(f);
    if (len < 286) {
        printf("resource file length %ld\n", len);
        return 1;
    }
    plat_shutdown();
    return 0;
}
