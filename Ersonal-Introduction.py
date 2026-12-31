
# =================================
# Personal Introduction
# Created by Farshid Hosseini
# =================================

name = "Farshid Hosseini"
username = "MfarshidH"
field = "Computer Engineering Student"

interests = [
    "Programming",
    "Web Development",
    "Artificial Intelligence"
]

social_media = {
    "GitHub": "https://github.com/MfarshidH",
    "Instagram": "https://www.instagram.com/m_farshid_h",
    "Telegram": "https://t.me/M_farshid_H",
    "X": "https://x.com/M_farshid_H"
}

print("================================")
print("       PERSONAL INTRODUCTION")
print("================================")

print(f"\nName: {name}")
print(f"Username: {username}")
print(f"Field: {field}")

print("\nMy Interests:")

for index, interest in enumerate(interests, start=1):
    print(f"{index}. {interest}")

print("\nSocial Media:")

for platform, link in social_media.items():
    print(f"{platform}: {link}")

print("\n================================")
print("     Thanks for Visiting!")
print("================================")
