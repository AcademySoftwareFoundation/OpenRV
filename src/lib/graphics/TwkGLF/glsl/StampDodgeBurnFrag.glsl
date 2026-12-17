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
uniform vec3 gain;

void main()
{
    float coverage = TEXTURE(stroke, gl_FragCoord.xy).a;
    vec3 pixelGain = mix(vec3(1.0), gain, coverage);
    FRAGCOLOR = vec4(pixelGain, coverage);
}
