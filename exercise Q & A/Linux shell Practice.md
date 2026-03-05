##### **ANSWERS:**

###### **Linux File System \& Navigation**

1. List all files (including hidden) in long format with human-readable sizes, sorted by modification time (newest first). Which flags? ***ls -lah (flags: -l used for long format, -a includes hidden files)*** 



2\. Print the absolute path of your current directory and store it in an environment variable CUR\_DIR. Which command or flags? ***$PWD*** 



3\. Change to your home directory using a shortcut, then in the same command change to the parent of your current directory. Which syntax? ***cd navigates to home directory and cd .. navigates to parent director***<b>y</b>



4\. Create the nested directory structure project/{src,bin,docs} in one command. Which flag allows this? ***mkdir -p project/{src,bin,docs} (flag: -p )***



5\. First run echo "hello" > file.txt and mkdir archive, then move file.txt into archive/ renaming it to file.bak, prompting before overwrite. Which flag?  ***mv -i file.txt archive/file.bat (flag: -i prompts before overwrite)***





###### **Permissions \& Ownership**

1. Set permissions on script.sh so owner has rwx, group has r-x, others none — first using numeric mode, then symbolic mode. Which syntaxes? 	***Numeric: chmod 750 script.sh (|r| = 4, |w| = 2, |x| = 1)***
1. 
***&nbsp;	Symbolic: chmod u=rwx,g=rx,o= script.sh*** 



2\. Change owner to alice and group to staff for /var/www/html recursively. Which flag? ***chown -R alice:staff /var/www/html (recursive flag: -R)*** 



3\. Create a symbolic link latest.log pointing to /var/log/syslog. Which flag, and how does a symbolic link differ from a hard link? ln -s /var/log/syslog latest.log (flag: -s) 



4\. You have a file owned by root:root at /opt/data.txt. Change its owner to you and group to users, without affecting any thing else. Which command?



###### **Text Processing, Redirection \& Piping**

1. First echo A > a.txt, echo B > b.txt, and echo C > c.txt, then concatenate a.txt, b.txt, and c.txt into all.txt

and display non-printing characters. Which flags?



2\. Print the literal string Hello, $USER! (without expanding $USER), then interpret \\n as a newline. Which flags?



3\. Open a large log file with line numbers displayed using less. Which flag, and what key do you press to search forward for “error”?



4\. Display the manual page for grep and jump directly to the “OPTIONS” section. How do you quit?



5\. First echo -e "a\\nb\\nc" > A.txt and echo -e "b\\nc\\nd" > B.txt, then list only the lines common to A.txt and B.txt. Which flag hides lines unique to the first file?



