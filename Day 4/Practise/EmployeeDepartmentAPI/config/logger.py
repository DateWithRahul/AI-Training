import logging
import os
# create logs folder
os.makedirs("logs", exist_ok=True)
# configure logging
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s  %(message)s",
    encoding="utf-8"
)


# create logger object 
logging = logging.getLogger(__name__)


#DEBUG
#Detailed info of debugging 
# INFO
# Successful operation and application activities
# WARNING
