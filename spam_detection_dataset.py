"""
Email Spam Detection Dataset
Contains 10 diverse email samples for testing prompt engineering techniques
"""

EMAILS = [
    {
        "id": 1,
        "subject": "URGENT: Claim Your $1,000,000 Prize NOW!!!",
        "body": "Congratulations! You've won $1,000,000 in our lottery! Click here immediately to claim your prize before it expires in 24 hours! Send your bank details to claim@lottery-winner.xyz",
        "ground_truth": "Spam",
        "category": "clear_spam"
    },
    {
        "id": 2,
        "subject": "Meeting Reminder: Project Review Tomorrow at 2 PM",
        "body": "Hi Team, This is a reminder about our project review meeting scheduled for tomorrow at 2 PM in Conference Room B. Please bring your progress reports. Best regards, Sarah",
        "ground_truth": "Not Spam",
        "category": "clear_legitimate"
    },
    {
        "id": 3,
        "subject": "Your Amazon Order #12345 Has Shipped",
        "body": "Hello, Your order has been shipped and will arrive by Friday. Track your package here: amazon.com/track/12345. Thank you for shopping with Amazon.",
        "ground_truth": "Not Spam",
        "category": "clear_legitimate"
    },
    {
        "id": 4,
        "subject": "Make $5000 Working From Home - No Experience Required!",
        "body": "Earn money fast! Work from home with no experience needed. Just pay $99 for our starter kit and start making thousands! Limited time offer! Act now!",
        "ground_truth": "Spam",
        "category": "clear_spam"
    },
    {
        "id": 5,
        "subject": "Your Bank Account Has Been Compromised - Verify Now",
        "body": "Dear Customer, We detected suspicious activity on your account. Click this link immediately to verify your identity: secure-bank-verify.net/login. Failure to verify within 24 hours will result in account suspension.",
        "ground_truth": "Spam",
        "category": "clear_spam"
    },
    {
        "id": 6,
        "subject": "Weekly Newsletter: Tech Industry Updates",
        "body": "Hello Subscriber, Here are this week's top tech stories: AI advancements, new smartphone releases, and cybersecurity tips. Read more on our website. Unsubscribe anytime.",
        "ground_truth": "Not Spam",
        "category": "clear_legitimate"
    },
    {
        "id": 7,
        "subject": "Exclusive Offer: 50% Off All Products Today Only!",
        "body": "Hi, We're offering 50% off everything in our store today! This is a special promotion for our valued customers. Shop now at our website. Use code SAVE50 at checkout.",
        "ground_truth": "Not Spam",
        "category": "borderline"
    },
    {
        "id": 8,
        "subject": "Re: Your Application for Software Engineer Position",
        "body": "Dear Applicant, Thank you for applying. We'd like to schedule an interview next week. Please reply with your availability. However, we need a $50 processing fee for background check.",
        "ground_truth": "Spam",
        "category": "borderline"
    },
    {
        "id": 9,
        "subject": "Password Reset Request for Your Account",
        "body": "You requested a password reset. Click here to reset: myservice.com/reset?token=abc123. If you didn't request this, please ignore this email. This link expires in 1 hour.",
        "ground_truth": "Not Spam",
        "category": "borderline"
    },
    {
        "id": 10,
        "subject": "Congratulations! You've Been Selected for a Free iPhone",
        "body": "You've been randomly selected to receive a FREE iPhone 15! Just pay $9.99 shipping. Click here now: free-iphone-giveaway.biz. Offer valid for next 30 minutes only!",
        "ground_truth": "Spam",
        "category": "clear_spam"
    }
]


def get_training_examples():
    """Returns examples for few-shot prompting"""
    return [
        {
            "subject": "Win a Free Vacation - Click Now!",
            "body": "You've won a free vacation to Hawaii! Click this link immediately to claim your prize!",
            "label": "Spam",
            "reason": "Unrealistic prize offer, urgency tactics, suspicious link"
        },
        {
            "subject": "Team Lunch Tomorrow at Noon",
            "body": "Hi everyone, let's meet at the cafeteria tomorrow at noon for team lunch. See you there!",
            "label": "Not Spam",
            "reason": "Normal workplace communication, no suspicious elements"
        },
        {
            "subject": "Limited Time: 90% Discount on Luxury Watches!",
            "body": "Get 90% off luxury watches! Send payment to claim your watch before stock runs out!",
            "label": "Spam",
            "reason": "Unrealistic discount, pressure to pay immediately, vague sender"
        }
    ]
