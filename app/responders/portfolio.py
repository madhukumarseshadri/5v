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
		response_headers=[]
		response_headers.append(("Content-type","text/html;charset=utf-8;"))
		#response_headers.append(("Cache-Control","no-store"))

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
		fn = abd + os.sep + 'html' + os.sep + "portfolio_seo.html"
		seo = h2o(fn)
		seo.reverse()
		for acell in seo:
			head[0].insertcell(acell)

		#get the top menu
		fn = abd + os.sep + 'html' + os.sep + "toprow.html"
		toprow = h2oo(fn)
		content = page.findcellbyid("content")
		content.insertcell(toprow)

		menuitem = toprow.findcellbyid("mi-portfolio")
		menuitem.addattrib("class","item active")
	
		p_fn = abd + os.sep + 'html' + os.sep +  'portfolio.html'

		portfolio=h2oo(p_fn)
		if portfolio:
			content.addcell(portfolio)
		
		p_fn = abd + os.sep + 'html' + os.sep +  'fixed.html'
		for cell in h2o(p_fn):
			content.addcell(cell)

		html=''
		for cell in home:
			html += cell.html()

		#f = open("/tmp/x.html","w")
		#f.write(page.html())
		#f.close()
		return (status, response_headers, html)
