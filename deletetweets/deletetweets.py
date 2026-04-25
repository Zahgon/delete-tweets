import io
import os
import sys
import json

import twitter
from datetime import datetime
from dateutil import parser


class TweetDestroyer(object):
    def __init__(self, twitter_api, dry_run=False):
        self.twitter_api = twitter_api
        self.dry_run = dry_run

    def destroy(self, tweet_id):
        pass


class TweetReader(object):
    def __init__(
        self,
        reader,
        since_date=None,
        until_date=None,
        filters=[],
        spare=[],
        min_likes=0,
        min_retweets=0,
    ):
        self.reader = reader
        self.since_date = (
            datetime.min
            if since_date is None
            else parser.parse(since_date, ignoretz=True)
        )
        self.until_date = (
            datetime.now()
            if until_date is None
            else parser.parse(until_date, ignoretz=True)
        )
        self.filters = filters
        self.spare = spare
        self.min_likes = 0 if min_likes is None else min_likes
        self.min_retweets = 0 if min_retweets is None else min_retweets

    def read(self):
        pass


def delete(
    tweetjs_path, since_date, until_date, filters, s, min_l, min_r, dry_run=False
):
    pass
