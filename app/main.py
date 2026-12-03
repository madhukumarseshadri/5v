"""
A Talkweb prepare generated file
gate.py
"""
from talkweb import *
from talkback import *
import os

def application(environ,start_response):

	abd = "/home/ogmjshnc/5v"

	router = abd + os.sep + "routes"

	responder=responders.uriresponder()
	pageresponder=responder.responderfromroutes(abd,environ,router)
	
	if not pageresponder:
		pageresponder=responder.respondusingmodule(abd,"portfolio",environ)

	status,response_headers,output=pageresponder.respond()
	output=bytes(output,"utf-8")	

	start_response(status,response_headers)
	yield output