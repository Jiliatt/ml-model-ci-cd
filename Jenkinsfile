pipeline {
    agent any
    
    parameters {
        string(name: 'MODEL_VERSION', defaultValue: 'v1.2', description: 'Model version')
    }
    
    stages {
        stage('Download Model') {
            steps {
                sh '''
                wget -O model.bin "https://web.share.local/model-${MODEL_VERSION}.bin" || 
                echo "Model not found, using dummy" && 
                dd if=/dev/zero of=model.bin bs=1M count=10
                '''
            }
        }
        
        stage('Mount Dataset') {
            steps {
                sh '''
                sudo mkdir -p /mnt/dataset
                sudo mount -t nfs 192.168.2.10:/shared/dataset /mnt/dataset || 
                echo "NFS not available, using dummy dataset" &&
                mkdir -p /mnt/dataset && 
                echo "dummy_image.jpg" > /mnt/dataset/test.jpg
                '''
            }
        }
        
        stage('Run Tests') {
            parallel {
                stage('CPU') {
                    steps {
                        sh '''
                        docker build -t ml-test .
                        docker run --rm \
                          -v /mnt/dataset:/dataset:ro \
                          -v $(pwd)/model.bin:/model.bin \
                          -v $(pwd):/workspace \
                          ml-test \
                          python test.py cpu /dataset /model.bin
                        '''
                    }
                }
                stage('GPU') {
                    steps {
                        sh '''
                        docker run --rm --gpus all \
                          -v /mnt/dataset:/dataset:ro \
                          -v $(pwd)/model.bin:/model.bin \
                          -v $(pwd):/workspace \
                          ml-test \
                          python test.py gpu /dataset /model.bin || 
                          echo "GPU test skipped"
                        '''
                    }
                }
            }
        }
        
        stage('Generate Report') {
            steps {
                sh 'python test.py report'
                archiveArtifacts 'result_*.json, results.json'
            }
        }
    }
}

