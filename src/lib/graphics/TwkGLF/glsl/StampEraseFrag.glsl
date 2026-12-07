//
// Copyright (C) 2026  Autodesk, Inc. All Rights Reserved.
//
// SPDX-License-Identifier: Apache-2.0
//
#if __VERSION__ >= 150
out vec4 FragColor;
#define FRAGCOLOR FragColor
#define TEXTURE texture
#else
#extension GL_ARB_texture_rectangle : require
#define FRAGCOLOR gl_FragColor
#define TEXTURE texture2DRect
#endif

uniform sampler2DRect stroke;
uniform sampler2DRect original;
uniform float opacity;

void main()
{
    float coverage = TEXTURE(stroke, gl_FragCoord.xy).a * opacity;
    FRAGCOLOR = vec4(TEXTURE(original, gl_FragCoord.xy).rgb * coverage, coverage);
}
