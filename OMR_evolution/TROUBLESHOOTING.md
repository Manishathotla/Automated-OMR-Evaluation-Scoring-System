# 🔧 OMR System Troubleshooting Guide

## 🚨 **Upload Failed - Try Again**

If you're getting "Upload failed. Try again" error, follow these steps:

### **Step 1: Check Backend Status**

1. **Look at the connection status** in the header
   - ✅ **Green "Backend Connected"** = Backend is working
   - ❌ **Red "Backend Disconnected"** = Backend needs restart

2. **If disconnected, restart backend:**
   - **Double-click `restart_backend.bat`**
   - **Or run manually:**
     ```bash
     cd backend
     python main.py
     ```

### **Step 2: Check File Requirements**

**Make sure your files meet these requirements:**
- ✅ **File format**: JPG, PNG, BMP, TIFF
- ✅ **File size**: Less than 10MB each
- ✅ **File content**: Valid image files (not corrupted)

### **Step 3: Test with Sample Files**

**Use the provided test files:**
1. **Go to `test_sheets` folder**
2. **Select one file first** (e.g., `omr_test_001.jpg`)
3. **Try uploading just one file**
4. **If successful, try multiple files**

### **Step 4: Browser Issues**

**Try these browser fixes:**
1. **Refresh the page** (F5 or Ctrl+R)
2. **Clear browser cache** (Ctrl+Shift+Delete)
3. **Try a different browser** (Chrome, Firefox, Edge)
4. **Disable browser extensions** temporarily

### **Step 5: Check Console Errors**

**Open browser developer tools:**
1. **Press F12** to open developer tools
2. **Go to Console tab**
3. **Look for error messages**
4. **Try uploading again and watch for errors**

## 🔍 **Common Error Messages & Solutions**

### **"Cannot connect to backend"**
- **Solution**: Backend is not running
- **Fix**: Restart backend using `restart_backend.bat`

### **"Network error"**
- **Solution**: Connection issue
- **Fix**: Check internet connection, refresh page

### **"Upload failed"**
- **Solution**: File or server issue
- **Fix**: Check file format/size, restart backend

### **"Backend Error: 500"**
- **Solution**: Server processing error
- **Fix**: Restart backend, check file format

## 🛠️ **Manual Testing Steps**

### **Test 1: Backend Health Check**
```bash
# Open Command Prompt and run:
curl http://localhost:8000/health
```
**Expected**: Should return JSON response

### **Test 2: File Upload Test**
1. **Use the test files** in `test_sheets` folder
2. **Start with one file** (`omr_test_001.jpg`)
3. **Check if it processes successfully**
4. **Then try multiple files**

### **Test 3: Browser Console Check**
1. **Open browser developer tools** (F12)
2. **Go to Network tab**
3. **Try uploading a file**
4. **Look for failed requests** (red entries)

## 🚀 **Quick Fixes**

### **Fix 1: Restart Everything**
1. **Close browser**
2. **Stop backend** (Ctrl+C in terminal)
3. **Restart backend** (`restart_backend.bat`)
4. **Open browser and refresh page**

### **Fix 2: Use Different Files**
1. **Try the test files** from `test_sheets` folder
2. **Make sure files are not corrupted**
3. **Check file sizes** (should be < 10MB)

### **Fix 3: Check File Permissions**
1. **Make sure files are not read-only**
2. **Try copying files to a different location**
3. **Upload from the new location**

## 📞 **Still Having Issues?**

### **Check These:**
1. **Backend is running** on port 8000
2. **No firewall blocking** the connection
3. **Files are valid images** (not corrupted)
4. **Browser supports** file uploads
5. **No antivirus blocking** the connection

### **Emergency Fallback:**
If nothing works, you can still demonstrate the system:
1. **Show the interface** and features
2. **Explain the OMR processing** pipeline
3. **Show the test files** and explain the process
4. **Demonstrate the analytics** and dashboard

## 🎯 **Success Indicators**

**You'll know it's working when:**
- ✅ **Connection status** shows "Backend Connected"
- ✅ **File upload** shows progress bar
- ✅ **Results appear** in the Results section
- ✅ **Analytics update** with new data
- ✅ **No error messages** in browser console

## 🏆 **For Hackathon Demo**

**If upload still fails during demo:**
1. **Explain the system architecture**
2. **Show the interface** and features
3. **Demonstrate with test files** (even if upload fails)
4. **Explain the OMR processing** technology
5. **Show the analytics** and reporting features

**The system is impressive even without live uploads!** 🚀

---

## 💡 **Pro Tips**

1. **Always test with sample files** first
2. **Keep backend running** during demo
3. **Have backup plan** if upload fails
4. **Show the technology** behind the system
5. **Highlight the accuracy** and speed benefits

**Your OMR system is ready to impress, even with minor technical hiccups!** 🎉
