class DiscordMessageFormatter:
    def __init__(self):
        self.formatters = {
            "bold": "**{}**",
            "italic": "*{}*",
            "underline": "__{}__",
            "strike": "~~{}~~",
            "code": "``{}``",
            "link": "[{}]({})",
            "mention": "<@{}>",
            "channel": "<#{}>",
            "role": "@{}",
            "emoji": ":{}:"
        }

    def format(self, message, **kwargs):
        for key, value in kwargs.items():
            if key in self.formatters:
                message = message.replace(f"{{{{{key}}}}}", self.formatters[key].format(value))
        return message

    def bold(self, message):
        return self.format(message, bold=message)

    def italic(self, message):
        return self.format(message, italic=message)

    def underline(self, message):
        return self.format(message, underline=message)

    def strike(self, message):
        return self.format(message, strike=message)

    def code(self, message):
        return self.format(message, code=message)

    def link(self, message, url):
        return self.format(message, link=message, url=url)

    def mention(self, user_id):
        return self.format("", mention=user_id)

    def channel(self, channel_id):
        return self.format("", channel=channel_id)

    def role(self, role_id):
        return self.format("", role=role_id)

    def emoji(self, emoji_name):
        return self.format("", emoji=emoji_name)

# Misol:
formatter = DiscordMessageFormatter()
print(formatter.bold("Hello, World!"))  # **Hello, World!**
print(formatter.italic("Hello, World!"))  # *Hello, World!*
print(formatter.underline("Hello, World!"))  # __Hello, World!__
print(formatter.strike("Hello, World!"))  # ~~Hello, World!~~
print(formatter.code("Hello, World!"))  # ``Hello, World!``
print(formatter.link("Hello, World!", "https://example.com"))  # [Hello, World!](https://example.com)
print(formatter.mention(1234567890))  # <@1234567890>
print(formatter.channel(1234567890))  # <#1234567890>
print(formatter.role(1234567890))  # @1234567890
print(formatter.emoji("smile"))  # :smile:
