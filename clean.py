#!/Users/davywentworth/.asdf/shims/python
import subprocess
branch = subprocess.getoutput("git symbolic-ref -q HEAD")
branch = "/".join(branch.split("/")[-2:])

print("Cleaning "+branch)
print("--------")

print("Checking out main")
subprocess.getoutput("git co main")

# print "Updating remote branch"
# subprocess.getoutput("git push fork "+branch+":"+branch+" -f")

print("Removing remote branch")
subprocess.getoutput("git push origin :davywentwortht2it/"+branch)
print("Removing local branch")
subprocess.getoutput("git branch -D "+branch)
