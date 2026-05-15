#!/Users/davywentworth/.asdf/shims/python
import subprocess
import os
current_project = subprocess.getoutput("basename `git rev-parse --show-toplevel`")
branch = subprocess.getoutput("git symbolic-ref -q HEAD")
branch = branch.split("/")[-1]
remote = "davywentwortht2it/"+branch
print("Pushing "+branch+" to origin...")

print(subprocess.getoutput("git push origin "+branch+":"+remote+" -f; open https://va.ghe.com/software/"+current_project+"/compare/"+os.environ["GIT_UPSTREAM"]+"..."+remote))
