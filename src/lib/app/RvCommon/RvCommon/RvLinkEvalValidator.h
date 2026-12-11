//
//  Copyright (c) 2026 Autodesk, Inc. All Rights Reserved.
//
//  SPDX-License-Identifier: Apache-2.0
//
#pragma once

#include <string>

namespace Rv
{

    //
    //  Strict validation of the -eval / -pyeval expression carried by an rvlink:// URL.
    //
    //  rvlink URLs can come from any web page, so the expression must never be free-form code.
    //  Only the calls issued by the ShotGrid / Flow Production Tracking web integration are
    //  accepted. The expression must be a ';'-separated list of statements, each one being
    //  a call of the form:
    //
    //      <allowed receiver>.<allowed function>(<arguments>)
    //
    //  where <arguments> may only contain integers, whitespace, the punctuation ,{}[]() , the type
    //  names int and string, and double-quoted string literals made of a restricted character set.
    //  Anything else (other identifiers, operators, escapes, comments, ...) is rejected.
    //
    //  Returns true only if expression consists solely of allowed statements.
    //
    bool isAllowedRvLinkEval(const std::string& expression);

} // namespace Rv
