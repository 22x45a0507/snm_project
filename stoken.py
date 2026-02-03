from itsdangerous import URLSafeTimedSerializer
secret_key='codegnan'
salt='Otpverify'
def endata(data):
    Serializer=URLSafeTimedSerializer(secret_key)
    return Serializer.dumps(data,salt=salt)

def dndata(data):
    Serializer=URLSafeTimedSerializer(secret_key)
    return Serializer.loads(data,salt=salt,max_age=30)

