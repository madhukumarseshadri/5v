"""
main
filename is used to call from url
all responders are myresponders if you did not notice
Copyright (c) Madhukumar Seshadri
"""
from wsgitalkback import *
from talkweb import *
from talksql import *
import config
import os

class myresponder(uiresponder):
	"""  self.environ self.usession and self.cookies """
	def respond(self):
		""" your response please """
		status = "200 OK"
		response_headers = []
		#response_headers.append(("Cache-Control","no-store"))

		wan = wsgialias(self.environ)
		#an = appname(self.environ)
		abd = appbasedir(self.environ)

		fn = abd + os.sep +  "videos" + os.sep + "example.h264"

		f = open(fn,"rb")
		#f.write(page.html())
		#f.close()
		return (status, response_headers,f.read())
