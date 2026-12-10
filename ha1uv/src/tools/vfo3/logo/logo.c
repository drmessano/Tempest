/* SPDX-License-Identifier: GPL-3.0-or-later
   Copyright (C) 2026 Tempitor. Part of Tempest, see LICENSE and NOTICE at the repository root. */
/* Tempest Yinxing boot logo: drawn with the stock emWin calls in place of the
   40 KB boot picture at 0x74000. Called from the boot paint at 0x15190 (was bl 0x2baa4).
   The picture is baked by build_logo.py from tools/vfo3/mock_yinxing.py into coloured rectangles (logo_data.h). */
typedef unsigned int u32; typedef unsigned short u16; typedef unsigned char u8; typedef signed char s8;
#define FN(a,t) ((t)((a)|1))
#define GUI_SetColor       FN(0x42ba6,u32(*)(u32))
#define GUI_SetFont        FN(0x42be0,const void*(*)(const void*))
#define GUI_SetTextMode    FN(0x42cd4,int(*)(int))
#define GUI_FillRect       FN(0x41ae8,void(*)(int,int,int,int))
#define GUI_DispStrHCenter FN(0x410b8,void(*)(const char*,int,int))   /* (s, centre x, y), sets TA_HCENTER */
#define LCD_Flush          FN(0xf18c,void(*)(void))
#define FONT8 ((const void*)0x68928)
#include "logo_data.h"

__attribute__((section(".text.start"))) void logo_draw(void) {
  GUI_SetColor(0xFF000000u); GUI_FillRect(0, 0, 159, 127);          /* black */
  const u8 (*r)[4] = RC;
  for (int i = 0; i < NCOL; i++) {
    GUI_SetColor(0xFF000000u | PAL[i]);
    for (int k = 0; k < CNT[i]; k++, r++) GUI_FillRect((*r)[0], (*r)[1], (*r)[2], (*r)[3]);
  }
  const void *of = GUI_SetFont(FONT8); int om = GUI_SetTextMode(2);
  GUI_SetColor(0xFF000000u | VER_RGB); GUI_DispStrHCenter(VER, 80, VER_Y);
  GUI_SetTextMode(om); GUI_SetFont(of);
  LCD_Flush();
}
