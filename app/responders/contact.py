"""
Author Madhukumar Seshadri
"""
from talkback import *
from talkweb import *
import os

class myresponder(uiresponder):
	"""  self.environ self.usession and self.cookies """
	def respond(self):
		""" your response please """
		status = "200 OK"
		response_headers = []
		response_headers.append(("Content-type","text/html;charset=utf-8;"))

		#qsformdata = formdata.fromurlenc(http_transport.xtract_qs(self.qs))
		abd = self.appbasedir

		#fn = config.htdocs + os.sep + config.approot + os.sep + "main.html"
		fn = abd + os.sep + 'html' + os.sep + "home.html"
		home = h2o(fn)
		page=None
		for cell in home:
			if cell.tag == "html":
				page=cell
		
		#get the top menu
		fn = abd + os.sep + 'html' + os.sep + "toprow.html"
		toprow = h2oo(fn)
		content = page.findcellbyid("content")
		content.insertcell(toprow)

		p_fn = abd + os.sep + 'html' + os.sep +  'contact.html'

		contact=h2o(p_fn)
		for cell in contact:
			content.addcell(cell)
	
		html=''
		for cell in home:
			html += cell.html()
		return (status, response_headers, html)
