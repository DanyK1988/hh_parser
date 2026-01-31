BOT_NAME = "myparser"

SPIDER_MODULES = ["myparser.spiders"]
NEWSPIDER_MODULE = "myparser.spiders"

AUTOTHROTTLE_ENABLED = True
ROBOTSTXT_OBEY=False
LOG_LEVEL="DEBUG"

REQUEST_FINGERPRINTER_IMPLEMENTATION = "2.7"
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
FEED_EXPORT_ENCODING = "utf-8"

ITEM_PIPELINES = {
   'myparser.pipelines.DatabasePipeline': 300,
}