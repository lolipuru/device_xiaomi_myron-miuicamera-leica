#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2024 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/xiaomi/myron-miuicamera',
    'vendor/xiaomi/myron',
    'vendor/xiaomi/sm8850-common',
]

blob_fixups: blob_fixups_user_type = {
    'odm/lib64/libmialgoengine_custom.so': blob_fixup()
        .sig_replace('20 01 48 7A 21 02 02 54 00 E4 00 6F', '20 01 48 7A 1F 20 03 D5 00 E4 00 6F'),
    'system/lib64/libcamera_algoup_jni.xiaomi.so': blob_fixup()
        .add_needed('libgui_shim_miuicamera.so')
        .sig_replace('08 AD 40 F9', '08 A9 40 F9'),
    'system/lib64/libcamera_mianode_jni.xiaomi.so': blob_fixup()
        .add_needed('libgui_shim_miuicamera.so'),
    'system/lib64/libmicampostproc_client.so': blob_fixup()
        .remove_needed('libhidltransport.so'),
    'system/priv-app/MiuiCamera/MiuiCamera.apk': blob_fixup()
        .apktool_patch('patches'),
    'odm/lib64/libmicamera_adapter.so': blob_fixup()
        .binary_regex_replace(
            (
                b'\\?\x23\x03\xd5\xff\xc3\x01\xd1\xfd\\{\x04\xa9'
                b'(\xf5\\+\x00\xf9\xf4\x4f\x06\xa9\xfd\x03\x01\x91'
                b'\x55\xd0\x3b\xd5\x00\xe4\x00\x6f\xa8\x16\x40\xf9'
                b'\xa8\x83\x1f\xf8\xe8\x43\x00\x91\x20\x00\x40\xf9'
                b'\x81\xfc\xff\x90\x21\x88\x09\x91)'
            ),
            b'\x5f\x24\x03\xd5\x00\x00\x80\x52\xc0\x03\x5f\xd6\\1',
        ),
}  # fmt: skip

module = ExtractUtilsModule(
    'myron-miuicamera',
    'xiaomi',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
