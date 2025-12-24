import logging

logging.basicConfig(level=logging.DEBUG, 
                    format = "%(asctime)s - %(levelname)s - %(message)s",
                    filename = "log.log",
                    filemode = 'w')

# logging.debug("this is a debug massage")
# logging.info("this is a info massage")
# logging.warning("this is a warrning massage")
# logging.error("this is a error massage")
# logging.critical("this is a critical massage") 