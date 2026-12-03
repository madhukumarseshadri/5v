"""
talkweb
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

		qsformdata = formdata.fromurlenc(http_transport.xtract_qs(self.qs))

		abd = self.appbasedir

		fn = abd + os.sep + 'html' + os.sep + "home.html"
		home = h2o(fn)
		page=None
		for cell in home:
			if cell.tag == "html":
				page=cell

		#seo - title / meta into head tag
		head = page.findcellbytagname("head")
		fn = abd + os.sep + 'html' + os.sep + "talkweb_seo.html"
		seo = h2o(fn)
		seo.reverse()
		for acell in seo:
			head[0].insertcell(acell)

		#get the top menu
		fn = abd + os.sep + 'html' + os.sep + "toprow.html"
		toprow = h2oo(fn)
		content = page.findcellbyid("content")
		content.insertcell(toprow)

		menuitem = toprow.findcellbyid("mi-talkweb")
		menuitem.addattrib("class","item active")
	
		p_fn = abd + os.sep + 'html' + os.sep +  'talkweb.html'

		talkweb=h2oo(p_fn)
		if talkweb:
			content.addcell(talkweb)

		#f = open("/tmp/x.html","w")
		#f.write(page.html())
		#f.close()
		html = ''
		for cell in home:
			html += cell.html()
		return (status, response_headers, html)