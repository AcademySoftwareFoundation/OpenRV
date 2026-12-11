//
//  Copyright (c) 2026 Autodesk, Inc. All Rights Reserved.
//
//  SPDX-License-Identifier: Apache-2.0
//

#include <RvCommon/RvLinkEvalValidator.h>

#include <array>
#include <cctype>
#include <cstddef>
#include <string>
#include <string_view>

namespace Rv
{

    namespace
    {
        //  Full "<receiver>.<function>" prefixes; the argument list must follow immediately.
        constexpr std::array<std::string_view, 5> kAllowedCalls = {
            "shotgun.theMode().setServerURLValue",
            "shotgun.sessionFromVersionIDs",
            "shotgun.compareFromVersionIDs",
            "shotgun_review_app.theMode().setServer",
            "shotgun_review_app.theMode().launchTimeline",
        };

        constexpr std::string_view kStatementSeparator = ";";
        constexpr std::string_view kAllowedArgumentPunctuation = ",{}[]()";
        constexpr std::string_view kAllowedStringPunctuation = " _.:/@%?=&+~-,";

        bool isAllowedStringCharacter(char character)
        {
            return std::isalnum(static_cast<unsigned char>(character)) != 0
                   || kAllowedStringPunctuation.find(character) != std::string_view::npos;
        }

        std::string_view trim(std::string_view text)
        {
            while (!text.empty() && std::isspace(static_cast<unsigned char>(text.front())) != 0)
            {
                text.remove_prefix(1);
            }
            while (!text.empty() && std::isspace(static_cast<unsigned char>(text.back())) != 0)
            {
                text.remove_suffix(1);
            }
            return text;
        }

        bool isAllowedTypeName(std::string_view word) { return word == "int" || word == "string"; }

        bool isLetter(char character) { return std::isalpha(static_cast<unsigned char>(character)) != 0; }

        //  Skips a double-quoted literal starting at position; returns false if it is malformed.
        bool skipStringLiteral(std::string_view text, std::size_t& position)
        {
            ++position; // opening quote
            while (position < text.size() && text[position] != '"')
            {
                if (!isAllowedStringCharacter(text[position]))
                {
                    return false;
                }
                ++position;
            }
            if (position == text.size())
            {
                return false; // unterminated string literal
            }
            ++position; // closing quote
            return true;
        }

        //  Skips a run of letters starting at position; returns true only for an allowed type name.
        bool skipTypeName(std::string_view text, std::size_t& position)
        {
            const std::size_t wordStart = position;
            while (position < text.size() && isLetter(text[position]))
            {
                ++position;
            }
            return isAllowedTypeName(text.substr(wordStart, position - wordStart));
        }

        //  The text after a call's opening parenthesis: literals and punctuation only.
        bool isAllowedArguments(std::string_view arguments)
        {
            int parenthesisDepth = 1; // the call's own opening parenthesis was already consumed
            std::size_t position = 0;

            while (position < arguments.size())
            {
                const char character = arguments[position];

                if (character == '"')
                {
                    if (!skipStringLiteral(arguments, position))
                    {
                        return false;
                    }
                }
                else if (isLetter(character))
                {
                    if (!skipTypeName(arguments, position))
                    {
                        return false;
                    }
                }
                else if (std::isdigit(static_cast<unsigned char>(character)) != 0
                         || std::isspace(static_cast<unsigned char>(character)) != 0)
                {
                    ++position;
                }
                else if (kAllowedArgumentPunctuation.find(character) != std::string_view::npos)
                {
                    if (character == '(')
                    {
                        ++parenthesisDepth;
                    }
                    else if (character == ')')
                    {
                        --parenthesisDepth;
                    }
                    ++position;
                    //  The call was closed before the end of the text: trailing code follows.
                    if (parenthesisDepth == 0 && position != arguments.size())
                    {
                        return false;
                    }
                }
                else
                {
                    return false;
                }
            }

            return parenthesisDepth == 0;
        }

        bool isAllowedStatement(std::string_view statement)
        {
            statement = trim(statement);

            for (const std::string_view allowedCall : kAllowedCalls)
            {
                if (statement.substr(0, allowedCall.size()) != allowedCall)
                {
                    continue;
                }

                const std::string_view remainder = trim(statement.substr(allowedCall.size()));
                if (remainder.empty() || remainder.front() != '(')
                {
                    return false;
                }
                return isAllowedArguments(remainder.substr(1));
            }

            return false;
        }

    } // namespace

    bool isAllowedRvLinkEval(const std::string& expression)
    {
        std::string_view remaining = expression;
        bool foundStatement = false;

        while (!trim(remaining).empty())
        {
            const std::size_t separatorPosition = remaining.find(kStatementSeparator);
            const std::string_view statement = remaining.substr(0, separatorPosition);

            if (!isAllowedStatement(statement))
            {
                return false;
            }
            foundStatement = true;

            if (separatorPosition == std::string_view::npos)
            {
                break;
            }
            remaining.remove_prefix(separatorPosition + kStatementSeparator.size());
        }

        return foundStatement;
    }

} // namespace Rv
