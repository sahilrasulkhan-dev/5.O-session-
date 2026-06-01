def calculate_score(screen_time, social_media, sleep, exercise, pickups):

    score = 100

    if screen_time > 8:
        score -= 25
    elif screen_time > 6:
        score -= 15

    if social_media > 4:
        score -= 20
    elif social_media > 2:
        score -= 10

    if sleep < 7:
        score -= 20

    if exercise < 30:
        score -= 15

    if pickups > 80:
        score -= 20
    elif pickups > 50:
        score -= 10

    return score


def get_status(score):
    if score >= 80:
        return "Excellent Digital Balance"
    elif score >= 60:
        return "Moderate Usage"
    elif score >= 40:
        return "Needs Improvement"
    else:
        return "Digital Overload Risk"


def show_recommendations(screen_time, sleep, exercise):

    print("\nRecommendations")

    if screen_time > 6:
        print("- Reduce non-essential screen time.")

    if sleep < 7:
        print("- Aim for at least 7-8 hours of sleep.")

    if exercise < 30:
        print("- Include at least 30 minutes of physical activity.")

    if screen_time <= 6 and sleep >= 7 and exercise >= 30:
        print("- Great balance. Maintain your routine.")


print("=" * 50)
print("      DIGITAL WELLBEING CHECKER")
print("=" * 50)

name = input("Enter your name: ")

while True:

    print("\nEnter your daily statistics\n")

    screen_time = float(input("Total Screen Time (hours): "))
    social_media = float(input("Social Media Usage (hours): "))
    sleep = float(input("Sleep Duration (hours): "))
    exercise = int(input("Exercise Time (minutes): "))
    pickups = int(input("Phone Pickups Per Day: "))

    valid = True

    for value in [screen_time, social_media, sleep]:
        if value < 0:
            valid = False

    if exercise < 0 or pickups < 0:
        valid = False

    if valid:
        break

    print("\nPlease enter valid positive values.\n")

score = calculate_score(
    screen_time,
    social_media,
    sleep,
    exercise,
    pickups
)

status = get_status(score)

print("\n" + "=" * 50)
print("         DIGITAL WELLBEING REPORT")
print("=" * 50)

print("User:", name)
print("Wellbeing Score:", score, "/ 100")
print("Status:", status)

print("\nLifestyle Analysis")

if screen_time > 8:
    print("- High daily screen exposure detected.")

if social_media > 4:
    print("- Social media usage is above recommended levels.")

if sleep < 7:
    print("- Sleep duration is below healthy standards.")

if exercise >= 30:
    print("- Healthy physical activity maintained.")

show_recommendations(
    screen_time,
    sleep,
    exercise
)

print("\nThank you for using Digital Wellbeing Checker.")