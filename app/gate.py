"""
A Talkweb prepare generated file
Talkweb is Copyright of Madhukumar Seshadri
gate.py
Change and put your copyright here and remove below
A piece of advice, don't use code to write anything other http headers changes
either have a complete twp (page in tw lingo) or complete responder in app responder directory
"""
from talkweb import *
from talkback import *
import os

def application(environ,start_response):
	""" default handler for http request """
	status = '200 OK'

	#fd = formdata.fromrequest(environ)
	#print environ
	abd = os.path.dirname(__file__)

	print("abd",abd)
	
	router = abd + os.sep + "routes"

	responder=responders.uriresponder()
	pageresponder=responder.responderfromroutes(abd,environ,router)
	
	if not pageresponder:
		pageresponder=responder.respondusingmodule(abd,"portfolio",environ)

	status,response_headers,output=pageresponder.respond()
	output=bytes(output,"utf-8")	

	start_response(status,response_headers)
	yield output
	