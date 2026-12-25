// Type 0 CNC, 60 keys and 2 knobs. First version, never compiled or run on a board.
// The host must use the US keyboard layout: # ( ) and * depend on it.
#include QMK_KEYBOARD_H

enum layers { BASE, FN };

// AXIS's own shortcuts: R = run, P = pause, Esc = stop. S (a letter key) = resume.
#define GREEN  KC_R
#define YELLOW KC_P
#define PINK   KC_ESC

const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    // As drawn in tools/fusion/v6_small_enclosure_console.py, top row first.
    [BASE] = LAYOUT_ortho_5x12(
        GREEN, YELLOW, PINK, KC_F1, KC_F2, KC_F3, KC_F4, KC_F5, KC_F6, KC_F7,   KC_DEL,  KC_END,
        KC_1,  KC_2,   KC_3, KC_4,  KC_5,  KC_6,  KC_7,  KC_8,  KC_9,  KC_0,    KC_MINS, KC_EQL,
        KC_Q,  KC_W,   KC_E, KC_R,  KC_T,  KC_Y,  KC_U,  KC_I,  KC_O,  KC_PGUP, KC_UP,   KC_HOME,
        KC_A,  KC_S,   KC_D, KC_F,  KC_G,  KC_H,  KC_J,  KC_K,  KC_L,  KC_LEFT, MO(FN),  KC_RGHT,
        KC_Z,  KC_X,   KC_C, KC_V,  KC_B,  KC_N,  KC_M,  KC_P,  KC_DOT, KC_PGDN, KC_DOWN, KC_RCTL
    ),
    // Fn held. The three coloured keys do nothing here, so Fn cannot start a program.
    // Number row = the same keys with Shift. Enter needs two keys on purpose: it runs an MDI line.
    [FN] = LAYOUT_ortho_5x12(
        XXXXXXX, XXXXXXX, XXXXXXX, KC_F8,   KC_F9,   KC_F10,  KC_F11,  KC_F12,  XXXXXXX, XXXXXXX, KC_BSPC, _______,
        S(KC_1), S(KC_2), S(KC_3), S(KC_4), S(KC_5), S(KC_6), S(KC_7), S(KC_8), S(KC_9), S(KC_0), S(KC_MINS), S(KC_EQL),
        KC_TAB,  _______, _______, _______, _______, _______, _______, KC_LBRC, KC_RBRC, _______, _______, _______,
        _______, _______, _______, _______, _______, _______, _______, _______, _______, _______, _______, _______,
        KC_LSFT, _______, _______, _______, _______, _______, KC_SPC,  KC_SLSH, KC_COMM, _______, _______, KC_ENT
    ),
};

// Left knob: feed override. Right knob: spindle override. F13 to F16 do nothing until LinuxCNC
// is told to read them (see readme.md).
const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {
    [BASE] = {ENCODER_CCW_CW(KC_F13, KC_F14), ENCODER_CCW_CW(KC_F15, KC_F16)},
    [FN]   = {ENCODER_CCW_CW(XXXXXXX, XXXXXXX), ENCODER_CCW_CW(XXXXXXX, XXXXXXX)},
};
