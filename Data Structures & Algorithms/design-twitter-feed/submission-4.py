class Twitter:

    def __init__(self):
        self.tweets=defaultdict(list)
        self.relationship= defaultdict(set) # set for O1 removal
        self.timestamp=0


    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp+=1
        if userId in self.tweets:
            self.tweets[userId].append((self.timestamp,tweetId))
        else:
            self.tweets[userId]=[(self.timestamp,tweetId)]

    def getNewsFeed(self, userId: int) -> List[int]:
        follows=self.relationship[userId]
        feed=self.tweets[userId][:]
        for follow in follows:
            # follow is a id 
            feed.extend(self.tweets[follow])
        feed.sort(key=lambda x: x[0], reverse=True)
        return [tweetId for _, tweetId in feed[:10]]
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.relationship:
            self.relationship[followerId].add(followeeId)
        else:
            self.relationship[followerId]={followeeId}
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.relationship[followerId].discard(followeeId)
        
