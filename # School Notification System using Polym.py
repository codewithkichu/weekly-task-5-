# School Notification System using Polymorphism


class Notification:
    def send_message(self, message):
        print("Sending notification:", message)



class EmailNotification(Notification):
    def send_message(self, message):
        print("\nSending Email Notification...")
        print("Email Content:", message)
        print("Email sent successfully!")



class SMSNotification(Notification):
    def send_message(self, message):
        print("\nSending SMS Notification...")
        print("SMS Content:", message)
        print("SMS delivered successfully!")



class AppNotification(Notification):
    def send_message(self, message):
        print("\nSending App Notification...")
        print("App Message:", message)
        print("Push notification sent successfully!")



print("School Notification System")
print("1. Email")
print("2. SMS")
print("3. App Notification")

choice = int(input("Select Notification Method (1/2/3): "))
message = input("Enter message to send: ")

if choice == 1:
    notification = EmailNotification()
elif choice == 2:
    notification = SMSNotification()
elif choice == 3:
    notification = AppNotification()
else:
    print("Invalid Choice!")
    exit()


notification.send_message(message)