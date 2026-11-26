"""
Copyright (c) codeofandrin

This source code is licensed under the MIT license found in the
LICENSE file in the root directory of this source tree.
"""

from enum import Enum


class APIErrorType(Enum):
    # unexpected is on 0 (client side)
    unexpected = 0

    # rename
    invalid_file_type = 1
    no_exif_data = 2
    invalid_option = 3
    not_found = 5
    already_exists = 6
    no_permission = 7
    bad_char = 8
