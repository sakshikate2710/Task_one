class Player:
    def __init__(self,jn,n,r,w,Tname):
        self.jersey_no = jn
        self.name = n
        self.runs = r
        self.wicket = w
        self.team_name = Tname

    def setjersey(self, njn):
        self.jersey_no = njn 
    
    def setName(self,nn):
        self.name = nn
    
    def setRuns(self,updated_runs):
        self.runs = updated_runs
    
    def setWicket(self, updated_wicket):
        self.wicket = updated_wicket
    
    def setTeamName(self, New_Tname):
        self.team_name = New_Tname
    

    def getJersey_no(self):
        return self.jersey_no
    
    def getname(self):
        return self.name
    
    def getRuns(self):
        return self.runs
    
    def getwicket(self):
        return self.wicket
    
    def getTeamname(self):
        return self.team_name
 
p1 = Player(18,'Virat',124568,4,'RCB')
print(p1.name)
p1.setName("akshay Lawale")
print(p1.name)
print(p1.getJersey_no())
print(p1.getname())
print(p1.getRuns())
print(p1.getTeamname())
        
