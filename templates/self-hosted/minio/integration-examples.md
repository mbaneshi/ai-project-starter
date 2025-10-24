# MinIO Integration Examples for FastAPI, Next.js, and React Native

## FastAPI Integration

```python
# requirements.txt
boto3==1.35.0
python-multipart==0.0.6
aiofiles==23.2.1

# services/storage.py
import boto3
import aiofiles
from fastapi import UploadFile, HTTPException
from typing import Optional
import os
from datetime import datetime, timedelta

class MinIOService:
    def __init__(self):
        self.client = boto3.client(
            's3',
            endpoint_url=os.getenv('MINIO_ENDPOINT', 'https://storage.yourdomain.com'),
            aws_access_key_id=os.getenv('MINIO_ACCESS_KEY', 'minioadmin'),
            aws_secret_access_key=os.getenv('MINIO_SECRET_KEY', 'minioadmin123'),
            region_name='us-east-1'
        )
        self.bucket_name = os.getenv('MINIO_BUCKET', 'app-uploads')
    
    async def upload_file(self, file: UploadFile, folder: str = "uploads") -> dict:
        """Upload file to MinIO"""
        try:
            # Generate unique filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{folder}/{timestamp}_{file.filename}"
            
            # Upload file
            file_content = await file.read()
            self.client.put_object(
                Bucket=self.bucket_name,
                Key=filename,
                Body=file_content,
                ContentType=file.content_type
            )
            
            return {
                "filename": filename,
                "url": f"{os.getenv('MINIO_ENDPOINT')}/{self.bucket_name}/{filename}",
                "size": len(file_content),
                "content_type": file.content_type
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")
    
    async def download_file(self, filename: str) -> bytes:
        """Download file from MinIO"""
        try:
            response = self.client.get_object(Bucket=self.bucket_name, Key=filename)
            return response['Body'].read()
        except Exception as e:
            raise HTTPException(status_code=404, detail=f"File not found: {str(e)}")
    
    def generate_presigned_url(self, filename: str, expiration: int = 3600) -> str:
        """Generate presigned URL for file access"""
        try:
            url = self.client.generate_presigned_url(
                'get_object',
                Params={'Bucket': self.bucket_name, 'Key': filename},
                ExpiresIn=expiration
            )
            return url
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"URL generation failed: {str(e)}")
    
    def delete_file(self, filename: str) -> bool:
        """Delete file from MinIO"""
        try:
            self.client.delete_object(Bucket=self.bucket_name, Key=filename)
            return True
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Delete failed: {str(e)}")

# Initialize service
minio_service = MinIOService()

# API endpoints
@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    result = await minio_service.upload_file(file)
    return {"message": "File uploaded successfully", "data": result}

@app.get("/api/files/{filename}")
async def download_file(filename: str):
    file_content = await minio_service.download_file(filename)
    return Response(content=file_content, media_type="application/octet-stream")

@app.get("/api/files/{filename}/url")
async def get_file_url(filename: str, expiration: int = 3600):
    url = minio_service.generate_presigned_url(filename, expiration)
    return {"url": url, "expires_in": expiration}
```

## Next.js Integration

```typescript
// lib/minio.ts
import AWS from 'aws-sdk'

// Configure AWS SDK for MinIO
const s3 = new AWS.S3({
  endpoint: process.env.NEXT_PUBLIC_MINIO_ENDPOINT,
  accessKeyId: process.env.MINIO_ACCESS_KEY,
  secretAccessKey: process.env.MINIO_SECRET_KEY,
  s3ForcePathStyle: true,
  signatureVersion: 'v4',
  region: 'us-east-1'
})

export class MinIOService {
  private bucketName: string

  constructor() {
    this.bucketName = process.env.MINIO_BUCKET || 'app-uploads'
  }

  async uploadFile(file: File, folder: string = 'uploads'): Promise<string> {
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-')
    const filename = `${folder}/${timestamp}_${file.name}`

    const params = {
      Bucket: this.bucketName,
      Key: filename,
      Body: file,
      ContentType: file.type,
      ACL: 'public-read'
    }

    try {
      const result = await s3.upload(params).promise()
      return result.Location
    } catch (error) {
      console.error('Upload error:', error)
      throw new Error('Failed to upload file')
    }
  }

  async deleteFile(filename: string): Promise<void> {
    const params = {
      Bucket: this.bucketName,
      Key: filename
    }

    try {
      await s3.deleteObject(params).promise()
    } catch (error) {
      console.error('Delete error:', error)
      throw new Error('Failed to delete file')
    }
  }

  generatePresignedUrl(filename: string, expiration: number = 3600): string {
    const params = {
      Bucket: this.bucketName,
      Key: filename,
      Expires: expiration
    }

    return s3.getSignedUrl('getObject', params)
  }

  async listFiles(prefix: string = ''): Promise<any[]> {
    const params = {
      Bucket: this.bucketName,
      Prefix: prefix
    }

    try {
      const result = await s3.listObjectsV2(params).promise()
      return result.Contents || []
    } catch (error) {
      console.error('List error:', error)
      throw new Error('Failed to list files')
    }
  }
}

// Hook for file uploads
export const useFileUpload = () => {
  const [uploading, setUploading] = useState(false)
  const [progress, setProgress] = useState(0)
  const minioService = new MinIOService()

  const uploadFile = async (file: File, folder?: string): Promise<string> => {
    setUploading(true)
    setProgress(0)

    try {
      const url = await minioService.uploadFile(file, folder)
      setProgress(100)
      return url
    } catch (error) {
      throw error
    } finally {
      setUploading(false)
    }
  }

  return {
    uploadFile,
    uploading,
    progress
  }
}

// Component example
export const FileUploader: React.FC = () => {
  const { uploadFile, uploading, progress } = useFileUpload()
  const [fileUrl, setFileUrl] = useState<string>('')

  const handleFileChange = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    if (!file) return

    try {
      const url = await uploadFile(file, 'documents')
      setFileUrl(url)
    } catch (error) {
      console.error('Upload failed:', error)
    }
  }

  return (
    <div>
      <input
        type="file"
        onChange={handleFileChange}
        disabled={uploading}
      />
      {uploading && <div>Uploading... {progress}%</div>}
      {fileUrl && <div>File uploaded: {fileUrl}</div>}
    </div>
  )
}
```

## React Native CLI Integration

```typescript
// services/storage.ts
import AWS from 'aws-sdk'
import RNFS from 'react-native-fs'

// Configure AWS SDK for MinIO
AWS.config.update({
  accessKeyId: 'minioadmin',
  secretAccessKey: 'minioadmin123',
  region: 'us-east-1'
})

const s3 = new AWS.S3({
  endpoint: 'https://storage.yourdomain.com',
  s3ForcePathStyle: true,
  signatureVersion: 'v4'
})

export class MinIOService {
  private bucketName: string = 'app-uploads'

  async uploadFile(filePath: string, folder: string = 'uploads'): Promise<string> {
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-')
    const filename = `${folder}/${timestamp}_${filePath.split('/').pop()}`

    const fileContent = await RNFS.readFile(filePath, 'base64')
    const buffer = Buffer.from(fileContent, 'base64')

    const params = {
      Bucket: this.bucketName,
      Key: filename,
      Body: buffer,
      ContentType: 'application/octet-stream',
      ACL: 'public-read'
    }

    try {
      const result = await s3.upload(params).promise()
      return result.Location
    } catch (error) {
      console.error('Upload error:', error)
      throw new Error('Failed to upload file')
    }
  }

  async downloadFile(filename: string, localPath: string): Promise<void> {
    const params = {
      Bucket: this.bucketName,
      Key: filename
    }

    try {
      const result = await s3.getObject(params).promise()
      const buffer = Buffer.from(result.Body as ArrayBuffer)
      await RNFS.writeFile(localPath, buffer.toString('base64'), 'base64')
    } catch (error) {
      console.error('Download error:', error)
      throw new Error('Failed to download file')
    }
  }

  generatePresignedUrl(filename: string, expiration: number = 3600): string {
    const params = {
      Bucket: this.bucketName,
      Key: filename,
      Expires: expiration
    }

    return s3.getSignedUrl('getObject', params)
  }

  async deleteFile(filename: string): Promise<void> {
    const params = {
      Bucket: this.bucketName,
      Key: filename
    }

    try {
      await s3.deleteObject(params).promise()
    } catch (error) {
      console.error('Delete error:', error)
      throw new Error('Failed to delete file')
    }
  }
}

// Hook for React Native
export const useFileUpload = () => {
  const [uploading, setUploading] = useState(false)
  const [progress, setProgress] = useState(0)
  const minioService = new MinIOService()

  const uploadFile = async (filePath: string, folder?: string): Promise<string> => {
    setUploading(true)
    setProgress(0)

    try {
      const url = await minioService.uploadFile(filePath, folder)
      setProgress(100)
      return url
    } catch (error) {
      throw error
    } finally {
      setUploading(false)
    }
  }

  return {
    uploadFile,
    uploading,
    progress
  }
}

// Component example
import { launchImageLibrary, ImagePickerResponse } from 'react-native-image-picker'

export const FileUploader: React.FC = () => {
  const { uploadFile, uploading, progress } = useFileUpload()
  const [fileUrl, setFileUrl] = useState<string>('')

  const selectFile = () => {
    launchImageLibrary(
      {
        mediaType: 'photo',
        quality: 0.8,
        maxWidth: 1024,
        maxHeight: 1024
      },
      async (response: ImagePickerResponse) => {
        if (response.assets && response.assets[0]) {
          const filePath = response.assets[0].uri
          if (filePath) {
            try {
              const url = await uploadFile(filePath, 'photos')
              setFileUrl(url)
            } catch (error) {
              console.error('Upload failed:', error)
            }
          }
        }
      }
    )
  }

  return (
    <View>
      <TouchableOpacity onPress={selectFile} disabled={uploading}>
        <Text>Select File</Text>
      </TouchableOpacity>
      {uploading && <Text>Uploading... {progress}%</Text>}
      {fileUrl && <Text>File uploaded: {fileUrl}</Text>}
    </View>
  )
}
```

## Environment Variables

```bash
# .env
MINIO_ENDPOINT=https://storage.yourdomain.com
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin123
MINIO_BUCKET=app-uploads
MINIO_REGION=us-east-1

# Next.js specific
NEXT_PUBLIC_MINIO_ENDPOINT=https://storage.yourdomain.com
```

## Bucket Policies

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::app-uploads/*"
    },
    {
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::app-uploads/*",
      "Condition": {
        "StringEquals": {
          "s3:x-amz-acl": "public-read"
        }
      }
    }
  ]
}
```
